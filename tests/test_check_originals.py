"""The live check of the original files reports each address that does not answer."""

import http.server
import threading

import check_originals
import pytest

ANSWERS = {"/here": 200, "/moved": 301, "/gone": 404}


@pytest.fixture
def server():
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            code = ANSWERS.get(self.path, 404)
            self.send_response(code)
            if code == 301:
                self.send_header("Location", "/here")
            self.end_headers()
            self.wfile.write(b"x")

    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}"
    httpd.shutdown()
    httpd.server_close()


def test_an_answering_address_passes_and_a_redirect_is_followed(server):
    assert check_originals.failures([f"{server}/here", f"{server}/moved"]) == []


def test_a_missing_address_is_listed_with_its_status(server):
    assert check_originals.failures([f"{server}/here", f"{server}/gone"]) == [
        f"{server}/gone: 404"
    ]


def test_an_unreachable_host_is_listed(server):
    [line] = check_originals.failures(["http://127.0.0.1:1/x"])
    assert line.startswith("http://127.0.0.1:1/x: ")


def test_command_line_reports_the_failures(monkeypatch, capsys, server):
    monkeypatch.setattr(
        check_originals, "original_urls", lambda root: [f"{server}/gone"]
    )
    assert check_originals.main([]) == 1
    assert f"{server}/gone: 404" in capsys.readouterr().err


def test_command_line_exits_0_when_every_link_answers(monkeypatch, capsys, server):
    monkeypatch.setattr(
        check_originals, "original_urls", lambda root: [f"{server}/here"]
    )
    assert check_originals.main([]) == 0
    assert "links=1 failures=0" in capsys.readouterr().out
