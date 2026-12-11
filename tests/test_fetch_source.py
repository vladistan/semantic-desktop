"""A fetched source is written only when it equals the published checksum."""

import functools
import hashlib
import http.client
import http.server
import json
import threading

import fetch_source
import pytest

BODY = b"upstream bytes\n" * 8
FILE = "nie/nie.trig.in"


@pytest.fixture
def upstream(tmp_path, monkeypatch):
    """Serve one file in the layout of the source archive, and return its folder."""
    web = tmp_path / "web"
    raw = web / "data" / FILE
    info = web / "api" / FILE / "index.html"
    for path in (raw, info):
        path.parent.mkdir(parents=True)
    raw.write_bytes(BODY)
    info.write_text(
        json.dumps({"checksum": hashlib.sha256(BODY).hexdigest()}), encoding="utf-8"
    )
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(web)
    )
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}"
    monkeypatch.setattr(fetch_source, "INFO_URL", f"{url}/api/")
    monkeypatch.setattr(fetch_source, "RAW_URL", f"{url}/data/")
    monkeypatch.setattr(fetch_source, "SOURCES", tmp_path / "sources")
    (tmp_path / "sources").mkdir()
    yield raw
    server.shutdown()
    server.server_close()


def written(upstream):
    return list(fetch_source.SOURCES.iterdir())


def test_matching_file_is_written_under_its_flat_name(upstream):
    assert fetch_source.main([FILE]) == 0
    target = fetch_source.SOURCES / "v011_nie.trig.in"
    assert target.read_bytes() == BODY
    assert fetch_source.main([FILE]) == 0


def test_truncated_file_writes_nothing(upstream, capsys):
    upstream.write_bytes(BODY[:20])
    assert fetch_source.main([FILE]) == 1
    assert written(upstream) == []
    assert "checksum" in capsys.readouterr().err


def test_archived_file_with_other_bytes_stays(upstream, capsys):
    target = fetch_source.SOURCES / "v011_nie.trig.in"
    target.write_bytes(b"archived")
    assert fetch_source.main([FILE]) == 1
    assert target.read_bytes() == b"archived"
    assert "differs" in capsys.readouterr().err


def test_absent_file_writes_nothing(upstream, capsys):
    assert fetch_source.main(["nao/nao.trig.in"]) == 1
    assert written(upstream) == []
    assert "nao" in capsys.readouterr().err


def test_broken_transfer_is_reported_and_the_rest_is_tried(
    upstream, monkeypatch, capsys
):
    def broken(url):
        raise http.client.IncompleteRead(b"")

    monkeypatch.setattr(fetch_source, "get", broken)
    assert fetch_source.main([FILE, "nao/nao.trig.in"]) == 1
    err = capsys.readouterr().err
    assert FILE in err
    assert "nao/nao.trig.in" in err
