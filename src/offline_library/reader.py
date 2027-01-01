"""Read registered ZIM entries without executing archived scripts."""

from html import escape
from html.parser import HTMLParser
from urllib.parse import urlencode, urljoin, urlsplit, unquote
from .pack_manager import list_packs


def link(key, path, code=None):
    args = dict(pack=key, path=path)
    if code:
        args["code"] = code
    return "/read?" + urlencode(args)


class Article(HTMLParser):
    allowed = set(
        "a abbr article aside b blockquote br caption center cite code dd del details div dl dt em figcaption figure footer h1 h2 h3 h4 h5 h6 header hr i img kbd li main mark math nav ol p pre q s section small span strong sub summary sup table tbody td tfoot th thead tr u ul video audio source".split()
    )

    def __init__(self, key, path, code):
        super().__init__()
        self.key, self.path, self.code = key, path, code
        self.out = []
        self.skip = None

    def local(self, value):
        if value.startswith("#"):
            return value
        url = urlsplit(urljoin("https://offline.invalid/" + self.path, value))
        if url.scheme != "https" or url.netloc != "offline.invalid":
            return ""
        return link(self.key, unquote(url.path.lstrip("/")), self.code) + (
            "#" + url.fragment if url.fragment else ""
        )

    def handle_starttag(self, tag, attrs):
        if self.skip:
            return
        if tag in ("script", "style", "title", "iframe", "template"):
            self.skip = tag
            return
        if tag not in self.allowed:
            return
        safe = []
        for name, val in attrs:
            if not val:
                continue
            if name in ("src", "href", "poster"):
                try:
                    val = self.local(val)
                except ValueError:
                    continue
                if not val:
                    continue
            elif name not in (
                "id",
                "alt",
                "title",
                "colspan",
                "rowspan",
                "lang",
                "dir",
            ):
                continue
            safe.append(f'{name}="{escape(val)}"')
        if tag in ("video", "audio"):
            safe.append("controls")
        if tag == "img":
            safe.append('loading="lazy"')
        self.out.append("<" + tag + " " + " ".join(safe) + ">")

    def handle_endtag(self, tag):
        if self.skip:
            if tag == self.skip:
                self.skip = None
        elif tag in self.allowed:
            self.out.append("</" + tag + ">")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(escape(data))


def read(d, params, code=None):
    from libzim.reader import Archive

    key = params["pack"][0]
    path = params["path"][0]
    if key == "sample":
        f = d / "sample.zim"
        license = "CC BY-SA 4.0"
        name = "Lanterna"
    else:
        pack = list_packs(d)[key]
        f = d / "packs" / pack["file"]
        if (
            not pack.get("enabled")
            or f.resolve().parent != (d / "packs").resolve()
            or f.suffix != ".zim"
        ):
            raise KeyError(key)
        license = pack["license"]
        name = pack.get("title", key)
    z = Archive(str(f))
    if not z.has_entry_by_path(path):
        raise KeyError(path)
    entry = z.get_entry_by_path(path)
    for _ in range(12):
        if not entry.is_redirect:
            break
        entry = entry.get_redirect_entry()
    if entry.is_redirect:
        raise ValueError("Redirect loop")
    item = entry.get_item()
    mime = item.mimetype.split(";")[0]
    if mime.startswith(("image/", "audio/", "video/")) and mime != "image/svg+xml":
        return bytes(item.content), mime
    if mime not in ("text/html", "application/xhtml+xml"):
        raise ValueError("Unsupported")
    article = Article(key, entry.path, code)
    article.feed(bytes(item.content).decode("utf8", "replace"))
    article.close()
    home = "/?" + urlencode(dict(code=code)) if code else "/"
    page = f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
    <title>{escape(entry.title)} · Lanterna</title><style>body{{margin:auto;padding:18px;max-width:760px;line-height:1.6;font:18px/1.6 system-ui;color:#17243b;background:#fffcf5;overflow-wrap:anywhere}}
    a{{color:#115da1}}img,video,audio{{max-width:100%;height:auto}}table,pre{{max-width:100%;overflow:auto;display:block}}td,th{{border:1px solid #aaa;padding:5px}}header{{border-bottom:1px solid #bbb;padding:8px 0}}</style>
    <header><a href="{home}">← Lanterna</a> · {escape(name)} · {escape(license)}</header>
    <main>{"".join(article.out)}</main><footer>HiddenBytes · {escape(f.name)}</footer>"""
    return page.encode(), "text/html; charset=utf-8"
