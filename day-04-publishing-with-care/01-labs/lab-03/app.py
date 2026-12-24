import csv
from pathlib import Path
import sys

import pandas as pd
import streamlit as st

scripts = str(Path(__file__).resolve().parents[3] / "scripts")
if scripts not in sys.path:
    sys.path.insert(0, scripts)
from verify_day4_pair import verify_pair

st.title("Day 04 Handoff Dashboard")

package = Path(__file__).resolve().parent.parent / "lab-01" / "outputs" / "dataset-package"
data_path = package / "data" / "collection_curated.csv"
report_path = package / "checks" / "validation_report.md"

try:
    verify_pair(data_path, report_path)
except (OSError, ValueError, csv.Error) as error:
    st.warning(f"Package data and report could not be verified. Return to Day 4 Lab 01. {error}")
else:
    df = pd.read_csv(data_path)
    st.subheader("Data Preview")
    st.dataframe(df.head())

    st.subheader("Filters")
    rights = st.multiselect("Rights", sorted(df["rights"].unique()))
    place = st.multiselect("Place", sorted(df["place"].unique()))
    filtered = df
    if rights:
        filtered = filtered[filtered["rights"].isin(rights)]
    if place:
        filtered = filtered[filtered["place"].isin(place)]
    st.write(f"Rows after filter: {len(filtered)}")
    st.dataframe(filtered)

    st.subheader("Data Quality Status")
    st.markdown(report_path.read_text(encoding="utf-8"))
