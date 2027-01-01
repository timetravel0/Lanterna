import hashlib, io, pytest
from offline_library.transfer import fetch


@pytest.mark.parametrize("status", [200, 206])
def test_resume(tmp_path, monkeypatch, status):
    data = b"abcdef"
    path = tmp_path / "test.zim"
    path.write_bytes(data[:3])

    def open_url(req, timeout):
        assert req.get_header("Range") == "bytes=3-"
        r = io.BytesIO(data[3:] if status == 206 else data)
        r.status = status
        r.headers = {"Content-Range": "bytes 3-5/6", "Content-Length": "6"}
        return r

    monkeypatch.setattr("urllib.request.urlopen", open_url)
    fetch("https://example.org/", path, hashlib.sha256(data).hexdigest())
    assert path.read_bytes() == data


def test_short_read(tmp_path, monkeypatch):
    path = tmp_path / "sample"

    def response(*args, **kwargs):
        r = io.BytesIO(b"abc")
        r.status = 200
        r.headers = {"Content-Length": "6"}
        return r

    monkeypatch.setattr("urllib.request.urlopen", response)
    with pytest.raises(IOError):
        fetch("https://example.org/", path, "0" * 64)
    assert path.read_bytes() == b"abc"
