"""Tests for the vocabulary switcher, the page links and the page titles."""

from pathlib import Path

import gen_pages
import nav_hook
import pytest
import yaml

ROOT = Path(__file__).parent.parent
EXTRA = {
    "vocabularies": {
        "Core": {"nrl": "Representation"},
        "Personal": {"nco": "Contacts", "pimo": "Personal Information Model"},
    },
}


@pytest.mark.parametrize(
    ("url", "found"),
    [
        ("nco/", ("nco", "")),
        ("nco/datadict/", ("nco", "datadict/")),
        ("nco/reference/classes/Contact/", ("nco", "reference/")),
        ("original/nco/", (None, "")),
        ("", (None, "")),
    ],
)
def test_locate(url, found):
    assert nav_hook.locate(url, {"nco"}) == found


def test_switcher_keeps_the_page_type():
    values = nav_hook.navigation("nco/datadict/", EXTRA)

    links = [link for group in values["switcher"].values() for link in group]
    assert [(link.url, link.current) for link in links] == [
        ("nrl/datadict/", False),
        ("nco/datadict/", True),
        ("pimo/datadict/", False),
    ]
    assert [link.label for link in values["page_links"] if link.current] == [
        "Data dictionary"
    ]


def test_other_pages_have_no_page_links():
    values = nav_hook.navigation("licence/", EXTRA)

    assert values["page_links"] == []
    assert values["vocabulary"] == ""


def test_switcher_lists_every_module_once():
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    groups = config["extra"]["vocabularies"].values()

    listed = sorted(code for group in groups for code in group)

    assert listed == gen_pages.module_names(ROOT)


def test_switcher_covers_every_upstream_vocabulary():
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))

    shown = set(nav_hook.names(config["extra"]["vocabularies"]))

    assert shown == set(gen_pages.vocabularies(ROOT))


@pytest.mark.parametrize(
    ("page", "title"),
    [
        ("nco/index.html", "NCO · Contacts: Overview"),
        ("nco/datadict/index.html", "NCO · Contacts: Data dictionary"),
        ("nco/reference/index.html", "NCO · Contacts: Reference"),
        ("licence/index.html", "Licence"),
    ],
)
def test_built_page_title(built_site, page, title):
    content = (built_site / "site" / page).read_text(encoding="utf-8")

    assert f"<title>{title} - Semantic Desktop</title>" in content


def test_not_found_page_has_the_switcher(built_site):
    content = (built_site / "site/404.html").read_text(encoding="utf-8")

    assert 'href="/nco/"' in content


def test_built_rail_links_every_vocabulary(built_site):
    content = (built_site / "site/nco/index.html").read_text(encoding="utf-8")
    rail = content.split('class="sd-rail"')[1].split("</nav>")[0]

    assert "Files, media and activity" in rail
    assert 'href="../nfo/"' in rail
    assert "aria-disabled" not in rail


def test_built_rail_puts_home_above_the_groups(built_site):
    content = (built_site / "site/nco/index.html").read_text(encoding="utf-8")
    rail = content.split('class="sd-rail"')[1].split("</nav>")[0]
    links = rail.split('class="sd-rail__site"')[1]

    assert rail.index(">Home</a>") < rail.index("Foundation")
    assert ">Home</a>" not in links


def test_the_title_is_sized_by_the_longest_heading():
    for url in ("nco/", "nrl/", "licence/"):
        values = nav_hook.navigation(url, EXTRA)
        assert values["widest_vocabulary"] == "PIMO · Personal Information Model"


def test_built_title_holds_the_name_and_the_longest_heading(built_site):
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    groups = config["extra"]["vocabularies"].values()
    widest = max(
        (nav_hook.heading(code, name) for g in groups for code, name in g.items()),
        key=len,
    )
    content = (built_site / "site/nco/index.html").read_text(encoding="utf-8")

    assert '<span class="sd-bar__name">NCO · Contacts</span>' in content
    assert f'aria-hidden="true">{widest}</span>' in content


@pytest.mark.parametrize(
    "page",
    [
        "index.html",
        "licence/index.html",
        "changelog/index.html",
        "vocabularies/index.html",
        "original/index.html",
        "404.html",
    ],
)
def test_pages_without_tabs_show_no_badge(built_site, page):
    content = (built_site / "site" / page).read_text(encoding="utf-8")
    bar = content.split('class="md-header__inner')[1].split("</header>")[0]

    assert "sd-bar__title" not in bar
    assert "sd-pages" not in bar
    assert 'data-md-component="palette"' in bar
    assert 'data-md-component="search"' in bar
    assert "md-header__source" in bar


@pytest.mark.parametrize("page", ["nco/index.html", "nrl/datadict/index.html"])
def test_vocabulary_pages_keep_the_badge_and_the_tabs(built_site, page):
    content = (built_site / "site" / page).read_text(encoding="utf-8")
    bar = content.split('class="md-header__inner')[1].split("</header>")[0]

    assert "sd-bar__title" in bar
    assert "sd-pages" in bar
