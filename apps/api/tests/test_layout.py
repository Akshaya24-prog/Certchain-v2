import pytest
from pydantic import ValidationError

from certchain.schemas import Layout

NAME = {"key": "recipient_name", "x": 10, "y": 40, "width": 80, "height": 10}
QR = {"key": "qr_code", "x": 80, "y": 80, "width": 10, "height": 10}


def test_valid_layout():
    layout = Layout.model_validate({"fields": [NAME, QR]})
    assert len(layout.fields) == 2


@pytest.mark.parametrize(
    "fields",
    [
        [NAME],
        [NAME, NAME, QR],
        [{**NAME, "x": 50}, QR],
    ],
    ids=["missing_qr", "duplicate_key", "outside_page"],
)
def test_invalid_layout(fields):
    with pytest.raises(ValidationError):
        Layout.model_validate({"fields": fields})


def test_api_examples_layout():
    """The layout shown in docs/plan/03_DATABASE_AND_API/API_EXAMPLES.md."""
    Layout.model_validate(
        {
            "schema_version": 1,
            "fields": [
                {"key": "recipient_name", "x": 15, "y": 40, "width": 70, "height": 10,
                 "font_size": 6},
                {"key": "qr_code", "x": 84, "y": 78, "width": 9, "height": 13},
            ],
        }
    )
