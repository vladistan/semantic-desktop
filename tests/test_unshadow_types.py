"""A field named `date` keeps the date type."""

import unshadow_types

MODEL = """from datetime import (
    date,
    datetime
)

class Stamp:
    date: Optional[date] = Field(default=None, title="date")
    other: Optional[list[date]] = Field(default=None)
    at: Optional[datetime ] = Field(default=None)
"""


def test_annotations_use_an_alias_of_a_hidden_type(tmp_path):
    model = tmp_path / "model.py"
    model.write_text(MODEL, encoding="utf-8")
    assert unshadow_types.main([str(model)]) == 0
    text = model.read_text(encoding="utf-8")
    assert text.startswith("from datetime import date as date_type\n")
    assert "    date: Optional[date_type] = Field(" in text
    assert "    other: Optional[list[date_type]] = Field(" in text
    assert "    at: Optional[datetime ] = Field(" in text


def test_model_without_such_a_field_is_unchanged():
    text = MODEL.replace("    date: ", "    day: ")
    assert unshadow_types.unshadowed(text) == text
