"""Optional local Core encoder. Only install() is allowed to access the network."""

import datetime, json, platform, sqlite3, threading
from contextlib import closing
from .pack_manager import sha256

REV = "e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
SOURCE = (
    "https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
ARM = platform.machine().lower() in ("arm64", "aarch64")
MODEL = "model_qint8_arm64.onnx" if ARM else "model_quint8_avx2.onnx"
FILES = {
    "tokenizer.json": "2c3387be76557bd40970cec13153b3bbf80407865484b209e655e5e4729076b8",
    MODEL: (
        "783fea82d71a58179b830a4dbd2d58447e640609e98eedf9ffa12622d375a672"
        if ARM
        else "98a01d88b7de996cdea58c32ca71208c09968d143798814b2ea09d3439dc334f"
    ),
}
_lock = threading.RLock()
_cache = {}
_errors = {}


def verify(folder):
    for name, digest in FILES.items():
        if sha256(folder / name) != digest:
            raise ValueError("SHA-256 " + name)


class Encoder:
    def __init__(self, folder):
        import onnxruntime as ort
        from tokenizers import Tokenizer

        verify(folder)
        self.tokenizer = Tokenizer.from_file(str(folder / "tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=128)
        self.tokenizer.enable_padding(pad_id=1, pad_token="<pad>")
        opts = ort.SessionOptions()
        opts.intra_op_num_threads = 2
        opts.inter_op_num_threads = 1
        self.model = ort.InferenceSession(
            str(folder / MODEL), opts, providers=["CPUExecutionProvider"]
        )

    def encode(self, texts):
        import numpy as np

        batch = self.tokenizer.encode_batch(texts)
        ids = np.array([x.ids for x in batch], dtype=np.int64)
        mask = np.array([x.attention_mask for x in batch], dtype=np.int64)
        hidden = self.model.run(
            None,
            dict(input_ids=ids, attention_mask=mask, token_type_ids=np.zeros_like(ids)),
        )[0]
        vec = (hidden * mask[:, :, None].astype("float32")).sum(axis=1)
        return vec / np.maximum(np.linalg.norm(vec, axis=1, keepdims=True), 1e-9)


def build(d, report):
    import numpy as np

    folder = d / "semantic"
    encoder = Encoder(folder)
    digest = sha256(d / "core.db")
    with closing(sqlite3.connect(d / "core.db")) as con:
        rows = con.execute(
            "SELECT rowid,title,body FROM docs ORDER BY rowid"
        ).fetchall()
    batches = []
    for i in range(0, len(rows), 8):
        report(f"Core · {i + 1}/{len(rows)}")
        batches.append(
            encoder.encode(
                [title + ". " + body[:1200] for _, title, body in rows[i : i + 8]]
            )
        )
    tmp = folder / "new.npz"
    np.savez(tmp, ids=np.array([x[0] for x in rows]), vectors=np.concatenate(batches))
    manifest = dict(
        source=SOURCE,
        revision=REV,
        license="Apache-2.0",
        date=datetime.date.today().isoformat(),
        files=FILES,
        core=digest,
        index=sha256(tmp),
        documents=len(rows),
    )
    stage = folder / "manifest.tmp"
    stage.write_text(json.dumps(manifest, indent=2))
    with _lock:
        if digest != sha256(d / "core.db"):
            raise ValueError("Core changed")
        tmp.replace(folder / "index.npz")
        stage.replace(folder / "manifest.json")
        _cache.pop(d, None)
        _errors.pop(d, None)
    return len(rows)


def install(d, report):
    from .transfer import fetch

    folder = d / "semantic"
    folder.mkdir(exist_ok=True)
    for name, digest in FILES.items():
        target = folder / name
        if target.exists() and sha256(target) == digest:
            continue
        url = (
            SOURCE + "/resolve/" + REV + "/" + ("onnx/" if name == MODEL else "") + name
        )
        stage = folder / (name + ".part")
        fetch(
            url,
            stage,
            digest,
            progress=lambda size: report(f"{name} · {size / 1e6:.1f} MB"),
        )
        stage.replace(target)
    count = build(d, report)
    (folder / "enabled").touch()
    return f"MiniLM · {count} documenti / documents"


def disable(d):
    with _lock:
        (d / "semantic" / "enabled").unlink(missing_ok=True)
        _cache.pop(d, None)
        _errors.pop(d, None)
    return "Ricerca lessicale / Lexical search"


def status(d):
    if not (d / "semantic" / "enabled").exists():
        return "lexical"
    return "fallback" if d in _errors else "hybrid"


def fingerprint(d):
    folder = d / "semantic"
    return tuple(
        (s.st_mtime_ns, s.st_size)
        for s in (
            f.stat()
            for f in [
                d / "core.db",
                folder / "index.npz",
                folder / "manifest.json",
                *(folder / name for name in FILES),
            ]
        )
    )


def load(d):
    import numpy as np

    folder = d / "semantic"
    meta = json.loads((folder / "manifest.json").read_text())
    if (
        meta["files"] != FILES
        or meta["revision"] != REV
        or meta["core"] != sha256(d / "core.db")
        or meta["index"] != sha256(folder / "index.npz")
    ):
        raise ValueError("Indice non valido")
    with np.load(folder / "index.npz", allow_pickle=False) as f:
        return Encoder(folder), f["ids"], f["vectors"]


def nearest(d, q):
    with _lock:
        marker = fingerprint(d)
        if d not in _cache or _cache[d][0] != marker:
            _cache[d] = (marker, load(d))
        encoder, ids, vectors = _cache[d][1]
        scores = vectors @ encoder.encode([q[:1000]])[0]
        best = [(int(ids[i]), float(scores[i])) for i in scores.argsort()[::-1][:8]]
    with closing(sqlite3.connect(d / "core.db")) as con:
        con.row_factory = sqlite3.Row
        return [
            (
                dict(
                    con.execute("SELECT * FROM docs WHERE rowid=?", (i,)).fetchone(),
                    origin="core",
                ),
                score,
            )
            for i, score in best
        ]


def hybrid(d, q, lexical, limit):
    if not (d / "semantic" / "enabled").exists() or len(q.split()) < 2:
        return lexical[:limit]
    try:
        matches = nearest(d, q)
        _errors.pop(d, None)
    except Exception as exc:
        _errors[d] = str(exc)
        return lexical[:limit]
    if not matches or matches[0][1] < 0.32:
        return lexical[:limit]

    def identity(r):
        return (r.get("pack", r["origin"]), r["id"])

    pool = {identity(r): r for r in lexical}
    scores = {identity(r): 1 / (i + 2) for i, r in enumerate(lexical)}
    for i, (r, similarity) in enumerate(matches):
        if similarity < 0.32:
            continue
        key = identity(r)
        pool.setdefault(key, r)
        scores[key] = scores.get(key, 0) + 1.3 / (i + 2)
    if lexical and lexical[0]["origin"] in ("mappa", "vault"):
        scores[identity(lexical[0])] += 2
    return [pool[k] for k in sorted(scores, key=scores.get, reverse=True)[:limit]]
