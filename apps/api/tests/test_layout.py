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