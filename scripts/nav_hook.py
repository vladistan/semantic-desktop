"""Add the vocabulary switcher and the page links to every page of the site.

The vocabularies come from `extra` in mkdocs.yml.
"""

from typing import NamedTuple

# The folder and label of each page that every vocabulary has.
PAGES = (
    ("", "Overview"),
    ("datadict/", "Data dictionary"),
    ("reference/", "Reference"),
)


class Link(NamedTuple):
    url: str
    label: str
    text: str
    current: bool


def names(groups):
    """Map each vocabulary code to its short name, across all groups."""
    return {code: name for group in groups.values() for code, name in group.items()}


def locate(url, codes):
    """Return the vocabulary and page folder of a URL; no vocabulary gives None."""
    code, _, rest = url.partition("/")
    if code not in codes:
        return None, ""
    folder = next((f for f, _ in PAGES[1:] if rest.startswith(f)), "")
    return code, folder


def widest(found):
    """Return the longest vocabulary heading, which sizes the top bar title."""
    return max((heading(code, name) for code, name in found.items()), key=len)


def heading(code, name):
    return f"{code.upper()} · {name}"


def navigation(url, extra):
    """Return the template values for a page; the switcher keeps the page type."""
    groups = extra["vocabularies"]
    found = names(groups)
    code, folder = locate(url, found)
    switcher = {
        title: [
            Link(f"{c}/{folder}", c.upper(), name, c == code)
            for c, name in group.items()
        ]
        for title, group in groups.items()
    }
    pages = [
        Link(f"{code}/{f}", label, label, f == folder) for f, label in PAGES if code
    ]
    return {
        "switcher": switcher,
        "page_links": pages,
        "vocabulary": heading(code, found[code]) if code else "",
        "widest_vocabulary": widest(found),
    }


def page_title(values, url, title):
    """Name the page by its page link; a deeper page keeps its own title."""
    for link in values["page_links"]:
        if link.url == url:
            return f"{values['vocabulary']}: {link.label}"
    return f"{values['vocabulary']}: {title}"


def on_page_context(context, page, config, nav):
    values = navigation(page.url, config["extra"])
    if values["vocabulary"]:
        page.meta["title"] = page_title(values, page.url, page.title)
    context.update(values)
    return context


def on_template_context(context, template_name, config):
    # The 404 page is a template with no page of its own.
    context.update(navigation("", config["extra"]))
    return context
