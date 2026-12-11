"""Each row of the live check passes a correct host and fails a wrong answer."""

import http.server
import threading

import pytest
import smoke

W3 = "/semanticdesktop/"
FILES = {
    "m/m.yaml": b"yaml",
    "0.1.0/m.yaml": b"yaml",
    "0.1.0/m.ttl": b"ttl",
    "0.1.0/m.owl": b"owl",
    "0.1.0/m.jsonld": b"jsonld",
    "original/p/a.trig": b"trig",
    "original/p/a.trig.in": b"template",
    "original/p/a.html": b'<a href="b.html">b</a>',
    "m/index.html": b"<html>",
    "index.html": b"<html>",
}
TYPES = {
    "yaml": "text/yaml; charset=utf-8",
    "ttl": "text/turtle",
    "owl": "application/rdf+xml",
    "jsonld": "application/ld+json",
    "trig": "application/trig",
    "in": "application/trig",
    "html": "text/html",
}
NEGOTIATED = {
    "text/turtle": "ttl",
    "application/rdf+xml": "owl",
    "application/ld+json": "jsonld",
}


@pytest.fixture
def root(tmp_path):
    for name, source in (
        ("src/semanticdesktop/schema/m.yaml", "m/m.yaml"),
        ("sources/a.trig", "original/p/a.trig"),
        ("sources/a.trig.in", "original/p/a.trig.in"),
        ("sources/a.html", "original/p/a.html"),
        *((f"releases/{n}", n) for n in FILES if n.startswith("0.1.0/")),
    ):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(FILES[source])
    (tmp_path / "sources/index.yaml").write_text(
        "- {path: a.trig, site_path: original/p/a.trig}\n"
        "- {path: a.trig.in, site_path: original/p/a.trig.in}\n"
        "- {path: a.html, site_path: original/p/a.html}\n",
        encoding="utf-8",
    )
    return tmp_path


class Host:
    """A site and a w3id on loopback; `wrong` maps a path to a bad answer."""

    def __init__(self):
        self.wrong = {}
        host = self

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                status, headers, body = host.wrong.get(self.path) or host.answer(
                    self.path, self.headers.get("Accept", "")
                )
                self.send_response_only(status)
                for name, value in {"Server": "Netlify", **headers}.items():
                    self.send_header(name, value)
                self.end_headers()
                self.wfile.write(body)

        self.httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.httpd.server_port}"
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def answer(self, path, accept):
        if path.startswith(W3):
            return self.w3id(path.removeprefix(W3), accept)
        name = path.lstrip("/")
        if name.startswith("latest/"):
            return 302, {"Location": "/0.1.0/" + name.removeprefix("latest/")}, b""
        if not name or name.endswith("/"):
            name += "index.html"
        if name not in FILES:
            return 404, {}, b""
        return 200, {"Content-Type": TYPES[name.rsplit(".", 1)[1]]}, FILES[name]

    def w3id(self, name, accept):
        if not name:
            return 302, {"Location": f"{self.url}/"}, b""
        version, _, module = name.rpartition("/")
        folder = version or "latest"
        if "." in module:
            return 302, {"Location": f"{self.url}/{folder}/{module}"}, b""
        suffix = NEGOTIATED.get(accept)
        target = f"{folder}/{module}.{suffix}" if suffix else f"{module}/"
        return 303, {"Location": f"{self.url}/{target}"}, b""


@pytest.fixture
def host():
    made = Host()
    yield made
    made.httpd.shutdown()
    made.httpd.server_close()


def failures(root, host, **extra):
    rows = smoke.host_rows(root, host.url, lambda name: ["127.0.0.1"], "127.0.0.1")
    if extra.get("w3id"):
        rows += smoke.w3id_rows(root, host.url, host.url + W3)
    return smoke.run(rows)


def test_a_correct_host_passes(root, host):
    assert failures(root, host, w3id=True) == []


@pytest.mark.parametrize(
    "path,answer,row",
    [
        ("/", (200, {"Server": "other"}, b""), "host server"),
        ("/m/m.yaml", (200, {"Content-Type": TYPES["yaml"]}, b"old"), "bytes m/m.yaml"),
        (
            "/original/p/a.trig",
            (200, {"Content-Type": "application/trig"}, b"x"),
            "bytes original/p/a.trig",
        ),
        ("/0.1.0/m.ttl", (200, {"Content-Type": "text/plain"}, b"ttl"), "type .ttl"),
    ],
)
def test_wrong_host_answer_fails_its_row(root, host, path, answer, row):
    host.wrong[path] = answer
    [failure] = failures(root, host)
    assert failure.startswith(f"{row}:")


def test_wrong_apex_record_fails(root, host):
    rows = smoke.host_rows(root, host.url, lambda name: ["10.0.0.1"], "75.2.60.5")
    [failure] = smoke.run(rows)
    assert failure.startswith("apex record:")


def test_unreachable_host_fails_each_row(root):
    rows = smoke.host_rows(root, "http://127.0.0.1:1", lambda n: ["a"], "a")
    assert len(smoke.run(rows)) == len(rows) - 1


@pytest.mark.parametrize(
    "path,accept_row",
    [
        ("", "w3id base"),
        ("m", "w3id m text/turtle"),
        ("0.1.0/m.ttl", "w3id 0.1.0/m.ttl"),
    ],
)
@pytest.mark.parametrize("status", [200, 301])
def test_wrong_status_fails_its_w3id_row(root, host, path, accept_row, status):
    host.wrong[W3 + path] = (status, {}, b"")
    assert any(f.startswith(accept_row) for f in failures(root, host, w3id=True))


def test_wrong_location_fails_its_w3id_row(root, host):
    host.wrong[W3 + "0.1.0/m.ttl"] = (302, {"Location": f"{host.url}/0.1.0/m.owl"}, b"")
    found = failures(root, host, w3id=True)
    assert [f.split(":")[0] for f in found] == ["w3id 0.1.0/m.ttl"]


def test_command_line_exits_1_on_a_failure(root, monkeypatch, capsys):
    monkeypatch.chdir(root)
    assert smoke.main(["--site-url", "http://127.0.0.1:1"]) == 1
    assert "host server:" in capsys.readouterr().err


def test_command_line_exits_0_when_every_row_passes(root, host, monkeypatch):
    monkeypatch.chdir(root)
    monkeypatch.setenv("NETLIFY_APEX_IP", "127.0.0.1")
    assert smoke.main(["--site-url", host.url]) == 0


REWRITTEN = (200, {"Content-Type": "text/html"}, b'<a href="b">b</a>')


def test_a_saved_page_may_differ_by_the_hosts_link_rewriting(root, host):
    host.wrong["/original/p/a.html"] = REWRITTEN
    assert failures(root, host) == []


@pytest.mark.parametrize(
    "answer",
    [
        (404, {}, b""),
        (200, {"Content-Type": "text/plain"}, b"x"),
        REWRITTEN[:2] + (b"",),
    ],
    ids=["missing", "not html", "empty"],
)
def test_a_saved_page_that_is_missing_or_not_a_page_fails(root, host, answer):
    host.wrong["/original/p/a.html"] = answer
    [failure] = failures(root, host)
    assert failure.startswith("page original/p/a.html:")
