"""The generated pages: front, licence, changelog, vocabularies, modules, original-files links."""

import html
import re
from pathlib import Path

import gen_pages
import pytest
import yaml

ROOT = Path(__file__).parent.parent
MODULES = (
    "nrl",
    "nao",
    "nie",
    "nco",
    "pimo",
    "tmo",
    "nfo",
    "nuao",
    "nso",
    "ndo",
    "nmm",
    "nmo",
    "ncal",
    "nexif",
    "nid3",
)


def page(root, path):
    return (root / "site" / path).read_text(encoding="utf-8")


def text_of(markup):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", markup)).split())


@pytest.mark.parametrize(
    "statement",
    [
        "attributed adaptation",
        "BSD-style terms",
        "no endorsement by the original authors",
        "no longer resolve",
        "mirror until the official site is resolved",
        "Authors, please contact us",
    ],
)
def test_front_page_statements(built_site, statement):
    assert statement in text_of(page(built_site, "index.html"))


@pytest.mark.parametrize("link", ["nco/", "original/", "vocabularies/", "licence/"])
def test_front_page_links(built_site, link):
    content = page(built_site, "index.html").split("<article", 1)[1]
    assert f'href="{link}"' in content.split("</article>")[0]


def test_licence_page_holds_the_full_licence(built_site):
    block = re.search(
        r"<pre[^>]*>(.*?)</pre>", page(built_site, "licence/index.html"), re.S
    )
    licence = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert html.unescape(block[1]).strip() == licence.strip()


def test_changelog_page_holds_each_entry(built_site):
    entries = re.findall(r"^## (\S+)", (ROOT / "CHANGELOG.md").read_text(), re.M)
    shown = text_of(page(built_site, "changelog/index.html"))
    assert entries
    assert [v for v in entries if v not in shown] == []


@pytest.mark.parametrize("module", MODULES)
def test_module_page_links_to_the_live_page_and_the_original_files(built_site, module):
    content = page(built_site, f"{module}/index.html")
    documented = module != "nid3"  # upstream published no NID3 page
    assert (
        f'href="https://oscaf.sourceforge.net/{module}.html"' in content
    ) == documented
    assert ('>all original files</a>' in content) == documented
    assert "original/oscaf" not in content
    assert f'href="{module}.yaml"' in content


@pytest.mark.parametrize("module", MODULES)
def test_module_page_offers_only_files_the_site_holds(built_site, module):
    folder = built_site / "site" / module
    content = page(built_site, f"{module}/index.html")
    links = re.findall(r'href="([^"]+\.(?:yaml|ttl|owl|jsonld))"', content)
    assert links
    assert [link for link in links if not (folder / link).is_file()] == []


@pytest.mark.parametrize("module", MODULES)
def test_each_term_has_one_row_with_both_uris(built_site, module):
    content = page(built_site, f"{module}/index.html")
    terms = gen_pages.terms(built_site, module)
    ids = re.findall(r'<tr id="([^"]+)"', content)
    assert sorted(ids) == sorted(t.name for t in terms)
    for term in terms:
        assert term.uri.startswith(f"https://w3id.org/semanticdesktop/{module}#")
        assert term.legacy.startswith("http://www.semanticdesktop.org/ontologies/")


def test_term_rows_cover_classes_properties_and_individuals():
    terms = {t.name: t for t in gen_pages.terms(ROOT, "nco")}
    schema = yaml.safe_load((ROOT / "src/semanticdesktop/schema/nco.yaml").read_text())
    individuals = [v for e in schema["enums"].values() for v in e["permissible_values"]]
    assert terms["Affiliation"].kind == "class"
    assert terms["org"].kind == "property"
    assert terms[individuals[0]].kind == "individual"
    assert terms["AudioIMAccount"].deprecated
    assert not terms["Affiliation"].deprecated
    assert len(terms) == len(schema["classes"]) + len(schema["slots"]) + len(
        set(individuals)
    )


def test_original_page_links_every_upstream_address(built_site):
    content = page(built_site, "original/index.html")
    records = yaml.safe_load((ROOT / "sources/index.yaml").read_text())
    hrefs = set(re.findall(r'href="([^"]+)"', content))
    assert {r["upstream_url"] for r in records} <= hrefs
    assert "https://snapshot.debian.org/package/shared-desktop-ontologies/" in hrefs
    assert [h for h in hrefs if h.startswith(("original/", "../original/"))] == []


@pytest.mark.parametrize("module", MODULES)
def test_original_page_has_a_row_for_each_module(built_site, module):
    content = page(built_site, "original/index.html")
    legacy = "/ontologies/"
    row = re.search(rf'<tr id="{module}">(.*?)</tr>', content, re.S)
    assert row and legacy in row[1] and "href=" in row[1]


def test_original_page_says_it_serves_no_copy(built_site):
    shown = text_of(page(built_site, "original/index.html"))
    assert "does not serve the original files" in shown
    assert "BSD-style or CC BY-SA 3.0" in shown


@pytest.mark.parametrize(
    "row",
    [
        "nco http://www.semanticdesktop.org/ontologies/2007/03/22/nco# https://w3id.org/semanticdesktop/nco#",
    ],
)
def test_vocabularies_page_names_each_upstream_vocabulary(built_site, row):
    assert row in text_of(page(built_site, "vocabularies/index.html"))


def test_vocabulary_without_a_known_namespace_is_not_recorded(tmp_path):
    listing = tmp_path / gen_pages.LISTING
    listing.parent.mkdir(parents=True)
    listing.write_text(
        'href="/src/shared-desktop-ontologies/0.11.0-1/xyz"', encoding="utf-8"
    )
    assert "xyz not recorded not yet modelled" in text_of(
        gen_pages.vocabulary_page(tmp_path)
    )


def test_missing_page_lists_the_modules(built_site):
    content = page(built_site, "404.html")
    for target in (*MODULES, "vocabularies"):
        assert f'href="/{target}/"' in content


def test_reference_pages_hold_no_remote_diagram(built_site):
    assert 'class="mermaid"' not in page(
        built_site, "nco/reference/classes/Role/index.html"
    )
