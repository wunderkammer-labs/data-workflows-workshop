"""Completed Day 3 rules for the Mill Ferry collection."""
import pandas as pd
import pandera.pandas as pa
from pandera.pandas import Check


def filled_in():
    return Check(lambda values: values.str.strip().ne(""), error="Enter a source value")


PLACES = ["Albany, NY", "Buffalo, NY", "New York City, NY", "Rochester, NY"]
RIGHTS = ["Public Domain", "CC BY 4.0", "Rights Reserved"]

# The three workshop checks to write in Lab 02.
id_format = Check.str_matches(r"^MF-[0-9]{4}$", error="Use MF- followed by four digits")
known_place = Check.isin(PLACES, error="Use a place from the rulebook")
allowed_rights = Check.isin(RIGHTS, error="Use a rights value from the rulebook")

schema = pa.DataFrameSchema(
    {
        "id": pa.Column(str, [filled_in(), id_format], unique=True, report_duplicates="all"),
        "title": pa.Column(str, filled_in()),
        "creator": pa.Column(str, filled_in()),
        "place": pa.Column(str, [filled_in(), known_place]),
        "date": pa.Column(
            str,
            [
                Check.str_matches(r"^[0-9]{4}$", error="Use a four-digit year"),
                Check(
                    lambda years: pd.to_numeric(years, errors="coerce").between(1850, 2020),
                    error="Use a year from 1850 to 2020",
                ),
            ],
        ),
        "description": pa.Column(str),
        "rights": pa.Column(str, [filled_in(), allowed_rights]),
    },
    strict=True,
    ordered=True,
)
