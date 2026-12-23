import pandera.pandas as pa
from pandera.pandas import Column, Check, DataFrameSchema

schema = DataFrameSchema({
    'id': Column(pa.Int64, Check.greater_than(0), nullable=False, coerce=True),
    'title': Column(str, Check.str_length(min_value=1), nullable=False),
    'creator': Column(str, Check.str_length(min_value=1), nullable=False),
    'place': Column(str, Check.isin(['New York City', 'Albany']), nullable=False),
    'rights': Column(str, Check.isin(['Public Domain', 'CC BY 4.0', 'Rights Reserved']), nullable=False),
    'date': Column(pa.Int64, Check.between(1800, 2025), nullable=False, coerce=True),
})
