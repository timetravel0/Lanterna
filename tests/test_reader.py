from offline_library.reader import Article, read
from offline_library.setup import install_core
import pytest


def test_rewrite():
    a = Article("book", "pages/a", "123456")
    a.feed(
        '<a href="../b#c">Test</a><img src="img.png" onerror="run()"><script>bad()</script><a href="https://remote.test">link</a>'
    )
    s = "".join(a.out)
    assert "path=b&amp;code=123456#c" in s and "pages%2Fimg.png" in s
    assert all(x not in s for x in ("remote.test", "onerror", "bad()"))


def test_sample(tmp_path):
    install_core(tmp_path)
    body, mime = read(tmp_path, dict(pack=["sample"], path=["guida-ustione"]))
    assert b"Lanterna" in body and mime.startswith("text/html")
    with pytest.raises(KeyError):
        read(tmp_path, dict(pack=["unknown"], path=["a"]))
