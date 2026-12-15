"""The brand colours of the stylesheet keep the contrast the brand kit asks for."""

import re
from pathlib import Path

import pytest

CSS = (Path(__file__).parent.parent / "docs/stylesheets/extra.css").read_text("utf-8")
SCHEMES = {"light": ":root,", "dark": '[data-md-color-scheme="slate"] {'}
PAIRS = [("button-text", "button-bg", 4.5), ("text", "bg", 4.5), ("heading", "bg", 4.5)]


def block(scheme):
    start = CSS.index(SCHEMES[scheme])
    return CSS[start : CSS.index("}", start)]


def colour(scheme, role):
    return re.search(rf"--brand-{role}: (#[0-9a-f]{{6}});", block(scheme))[1]


def luminance(hex_colour):
    channels = [int(hex_colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [
        c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels
    ]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(first, second):
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


@pytest.mark.parametrize("scheme", SCHEMES)
@pytest.mark.parametrize(("front", "back", "wanted"), PAIRS)
def test_pair_meets_its_contrast(scheme, front, back, wanted):
    assert contrast(colour(scheme, front), colour(scheme, back)) >= wanted


def test_vocabulary_label_is_the_inverse_of_the_page_links():
    label = CSS[CSS.index(".sd-bar__title {") :].split("}")[0]
    assert "background-color: var(--brand-button-bg)" in label
    assert "color: var(--brand-button-text)" in label
    assert "align-self: stretch" in label
    assert "padding: 0.3rem 0" not in label
