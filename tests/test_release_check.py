"""Each condition that stops a release, and the freeze of release files."""

import functools
import http.server
import shutil
import subprocess
import threading

import pytest
import release_check

# Built from parts, so this file holds no private reference itself.
BOARD_ID = "T" + "1234"
PLAN_ID = "SOME-PROJECT-" + "01"
LAN_HOST = "host.lan." + "v-lad.org"
HARNESS = "." + "claude/plans"


def git(root, *args):
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *args],
        cwd=root,
        check=True,
        capture_output=True,
    )


def write(root, name, text):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def commit(root, message="work"):
    git(root, "add", "-A")
    git(root, "commit", "-q", "--allow-empty", "-m", message)


def set_version(root, version):
    for name in ("m", "base"):
        write(root, f"src/semanticdesktop/schema/{name}.yaml", f"version: {version}\n")
    write(root, "src/semanticdesktop/__about__.py", f'__version__ = "{version}"\n')
    for suffix in ("ttl", "owl", "jsonld"):
        write(root, f"project/m/m.{suffix}", f"{suffix} {version}\n")


@pytest.fixture
def repo(tmp_path):
    """A repository with releases 0.1.0 and 0.2.0 tagged, and 0.3.0 frozen."""
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q")
    write(root, ".gitignore", "site/\n")
    log = "# Changes\n"
    for version in ("0.1.0", "0.2.0", "0.3.0"):
        set_version(root, version)
        log += f"\n## {version}\n\n- Release.\n"
        write(root, "CHANGELOG.md", log)
        release_check.freeze(root, version)
        commit(root, f"release {version}")
        if version != "0.3.0":
            git(root, "tag", f"v{version}")
    write(root, "site/index.html", '<a href="page/">p</a>')
    write(root, "site/page/index.html", '<a href="../index.html#top">home</a>')
    return root


def check(root, version="0.3.0", fetch=None):
    return release_check.check(root, version, root / "site", fetch or ok)


def ok(url):
    return 200, ""


def test_a_clean_release_passes(repo):
    assert check(repo).stops == []


def test_freeze_copies_the_stamped_files_and_the_base(repo):
    names = sorted(p.name for p in (repo / "releases/0.3.0").iterdir())
    assert names == ["base.yaml", "m.jsonld", "m.owl", "m.ttl", "m.yaml"]


def test_freeze_refuses_an_existing_release(repo):
    with pytest.raises(FileExistsError):
        release_check.freeze(repo, "0.3.0")


def test_edited_earlier_file_stops(repo):
    write(repo, "releases/0.1.0/m.ttl", "changed\n")
    assert check(repo).stops == ["releases/0.1.0/m.ttl differs from tag v0.1.0"]


def test_omitted_earlier_file_stops(repo):
    shutil.rmtree(repo / "releases/0.1.0")
    assert "releases/0.1.0/m.ttl is missing" in check(repo).stops


def test_recorded_removal_notice_passes(repo):
    write(repo, "releases/0.1.0/m.ttl", "Removed on request.\n")
    log = (repo / "CHANGELOG.md").read_text()
    write(repo, "CHANGELOG.md", log + "\nRemoved: releases/0.1.0/m.ttl\n")
    assert check(repo).stops == []


def test_stale_freeze_stops(repo):
    write(repo, "project/m/m.ttl", "newer\n")
    assert check(repo).stops == ["releases/0.3.0/m.ttl differs from the current output"]


def test_missing_freeze_stops(repo):
    shutil.rmtree(repo / "releases/0.3.0")
    assert "releases/0.3.0/m.yaml is missing" in check(repo).stops


def test_version_mismatch_stops(repo):
    stops = check(repo, "0.4.0").stops
    assert "src/semanticdesktop/schema/m.yaml has version 0.3.0, not 0.4.0" in stops
    assert "src/semanticdesktop/__about__.py has version 0.3.0, not 0.4.0" in stops
    assert "CHANGELOG.md has no entry for 0.4.0" in stops


def test_broken_internal_link_stops(repo):
    write(repo, "site/index.html", '<a href="gone/">g</a>')
    assert check(repo).stops == ["index.html links to missing gone/"]


def test_links_in_original_files_are_not_checked(repo):
    write(repo, "site/original/a/page.html", '<a href="gone.html">g</a>')
    assert check(repo).stops == []


def test_latest_and_own_host_links_resolve_inside_the_site(repo):
    write(repo, "site/_redirects", "/latest/* /0.3.0/:splat 302\n")
    write(repo, "site/0.3.0/m.ttl", "x")
    write(
        repo,
        "site/index.html",
        '<a href="latest/m.ttl">a</a><a href="https://semanticdesktop.link/page/">b</a>',
    )
    assert check(repo).stops == []


def test_failing_external_link_is_listed_and_passes(repo):
    write(repo, "site/index.html", '<a href="https://example.org/x#a">x</a>')
    result = check(repo, fetch=lambda url: (404, ""))
    assert result.stops == []
    assert result.listed == ["https://example.org/x answers 404"]


@pytest.mark.parametrize(
    "status,location",
    [(401, ""), (403, ""), (302, "https://example.org/login?next=x")],
)
def test_private_external_link_stops(repo, status, location):
    write(repo, "site/index.html", '<a href="https://example.org/x">x</a>')
    result = check(repo, fetch=lambda url: (status, location))
    assert result.stops == ["https://example.org/x is not public"]


@pytest.fixture
def server(tmp_path):
    """A host that redirects `/old` to `/login` and refuses `/private`."""

    class Handler(http.server.SimpleHTTPRequestHandler):
        def do_HEAD(self):
            status = {"/private": 403, "/old": 301, "/moved": 301}.get(self.path, 200)
            self.send_response(status)
            if status == 301:
                self.send_header(
                    "Location", "/login" if self.path == "/old" else "/new"
                )
            self.end_headers()

    handler = functools.partial(Handler, directory=str(tmp_path))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}"
    httpd.shutdown()
    httpd.server_close()


@pytest.mark.parametrize("path", ["/private", "/old"])
def test_real_fetch_reports_a_private_link(repo, server, path):
    write(repo, "site/index.html", f'<a href="{server}{path}">x</a>')
    result = check(repo, fetch=release_check.fetch_status)
    assert result.stops == [f"{server}{path} is not public"]


def test_real_fetch_follows_an_ordinary_redirect(repo, server):
    write(repo, "site/index.html", f'<a href="{server}/moved">x</a>')
    result = check(repo, fetch=release_check.fetch_status)
    assert (result.stops, result.listed) == ([], [])


def test_unreachable_external_link_is_listed(repo):
    write(repo, "site/index.html", '<a href="http://127.0.0.1:1/">x</a>')
    result = check(repo, fetch=release_check.fetch_status)
    assert result.stops == []
    assert result.listed == ["http://127.0.0.1:1/ answers nothing"]


@pytest.mark.parametrize("text", [BOARD_ID, PLAN_ID, LAN_HOST, HARNESS])
def test_private_reference_in_the_tree_stops(repo, text):
    write(repo, "notes.md", f"see {text}\n")
    git(repo, "add", "-A")
    assert check(repo).stops == [
        f"notes.md holds a private reference: {m}" for m in release_check.private(text)
    ]


def test_private_reference_in_the_site_stops(repo):
    write(repo, "site/page/index.html", BOARD_ID)
    assert check(repo).stops == [
        f"site/page/index.html holds a private reference: {BOARD_ID}"
    ]


def test_private_reference_in_a_commit_since_the_last_tag_stops(repo):
    commit(repo, f"fix {BOARD_ID}")
    [stop] = check(repo).stops
    assert stop.endswith(f"holds a private reference: {BOARD_ID}")


def test_private_reference_in_an_upstream_file_is_listed(repo):
    write(repo, "sources/a.trig", BOARD_ID)
    git(repo, "add", "-A")
    result = check(repo)
    assert result.stops == []
    assert result.listed == [f"sources/a.trig holds a private reference: {BOARD_ID}"]


def test_author_address_is_public():
    assert release_check.private("vlad@" + "v-lad.org") == []


def test_command_line(repo, monkeypatch, capsys):
    monkeypatch.chdir(repo)
    assert release_check.main(["check", "0.3.0", "--site", "site"]) == 0
    assert release_check.main(["check", "0.9.0", "--site", "site"]) == 1
    assert "no entry for 0.9.0" in capsys.readouterr().err
    assert release_check.main(["freeze", "0.3.0"]) == 1
    set_version(repo, "0.4.0")
    assert release_check.main(["freeze", "0.4.0"]) == 0
    assert release_check.main(["freeze", "latest"]) == 2


def test_missing_site_stops(repo):
    shutil.rmtree(repo / "site")
    assert check(repo).stops == ["no built site in site"]


def test_untagged_release_folder_stops(repo):
    write(repo, "releases/0.4.0/m.ttl", "x")
    assert check(repo).stops == ["releases/0.4.0/m.ttl belongs to no release"]


@pytest.mark.parametrize("version", ["0.1.0", "0.3.0"])
def test_extra_release_file_stops(repo, version):
    write(repo, f"releases/{version}/extra.ttl", "x")
    assert check(repo).stops == [f"releases/{version}/extra.ttl belongs to no release"]


def test_pre_release_tag_keeps_the_commit_range(repo):
    commit(repo, f"fix {BOARD_ID}")
    git(repo, "tag", "v0.3.0-rc1")
    [stop] = check(repo).stops
    assert stop.endswith(BOARD_ID)


@pytest.mark.parametrize("path", ["/oauth2/authorize", "/sso", "/saml/start"])
def test_other_sign_in_redirects_stop(repo, path):
    write(repo, "site/index.html", '<a href="https://example.org/x">x</a>')
    result = check(repo, fetch=lambda url: (302, "https://example.org" + path))
    assert result.stops == ["https://example.org/x is not public"]


@pytest.mark.parametrize(
    "markup",
    [
        "<a href='gone/'>g</a>",
        "<a href=gone/>g</a>",
        '<a data-href="x" title="a>b" href="gone/">g</a>',
        '<iframe src="gone/"></iframe>',
    ],
)
def test_broken_link_in_any_markup_stops(repo, markup):
    write(repo, "site/index.html", markup)
    assert check(repo).stops == ["index.html links to missing gone/"]


@pytest.mark.parametrize(
    "url", ["http://semanticdesktop.link/gone", "https://www.semanticdesktop.link/gone"]
)
def test_other_forms_of_the_site_address_are_internal(repo, url):
    write(repo, "site/index.html", f'<a href="{url}">g</a>')
    assert check(repo).stops == [f"index.html links to missing {url}"]


@pytest.mark.parametrize("name", [f"notes/{BOARD_ID}.md", "sources/index.yaml"])
def test_private_name_or_own_index_stops(repo, name):
    write(repo, name, "x" if BOARD_ID in name else BOARD_ID)
    git(repo, "add", "-A")
    assert check(repo).stops == [f"{name} holds a private reference: {BOARD_ID}"]


def test_unreleased_changelog_entry_stops(repo):
    log = (repo / "CHANGELOG.md").read_text()
    write(repo, "CHANGELOG.md", log.replace("## 0.3.0", "## 0.3.0 — unreleased"))
    assert check(repo).stops == ["CHANGELOG.md has no entry for 0.3.0"]


def test_lan_host_matches_in_any_case():
    assert release_check.private(LAN_HOST.upper()) == [LAN_HOST.upper()]
