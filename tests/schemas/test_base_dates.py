from datetime import date
from typing import Optional

import pytest

from app.schemas.base import TransfermarktBaseModel


class _Dated(TransfermarktBaseModel):
    date_of_birth: Optional[date] = None


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("08/12/1996", date(1996, 12, 8)),  # McTominay: day first, day <= 12
        ("08.12.1996", date(1996, 12, 8)),
        ("22/06/1996", date(1996, 6, 22)),
        ("Dec 8, 1996", date(1996, 12, 8)),
        ("1996-12-08", date(1996, 12, 8)),
        ("", None),
        ("-", None),
    ],
)
def test_dates_are_read_day_first(raw, expected):
    assert _Dated(dateOfBirth=raw).date_of_birth == expected
