
import io
import pandas as pd
import streamlit as st

from parser import parse_coverage_xml, FileCoverage
from plotter import make_bar_figure, make_overall_pie_figure


st.set_page_config(page_title="Test Coverage Dashboard", layout="wide")

st.title("📊 Test Coverage Dashboard")
st.write("Visual analysis of test coverage generated using coverage.py and pytest.")


# --- Load data ---
try:
    file_data = parse_coverage_xml("coverage.xml")
except FileNotFoundError:
    st.error("coverage.xml not found. Please run `coverage run -m pytest` and `coverage xml` first.")
    st.stop()

if not file_data:
    st.warning("No coverage information found in coverage.xml.")
    st.stop()

# Convert to DataFrame for easier handling
df = pd.DataFrame(
    [
        {
            "file": fc.file,
            "coverage": fc.coverage,
            "statements": fc.total,
            "covered": fc.covered,
            "missed_lines_count": len(fc.missed_lines),
            "missed_lines": ", ".join(str(x) for x in fc.missed_lines),
        }
        for fc in file_data
    ]
)

overall_covered = df["covered"].sum()
overall_total = df["statements"].sum()
overall_pct = (overall_covered / overall_total * 100) if overall_total > 0 else 0.0

# --- Top metrics ---
col1, col2, col3 = st.columns(3)
col1.metric("Overall Coverage", f"{overall_pct:.2f}%")
col2.metric("Total Statements", int(overall_total))
col3.metric("Total Files", df.shape[0])

# --- Sorting options ---
sort_option = st.selectbox(
    "Sort files by",
    ("Coverage (high → low)", "Coverage (low → high)", "File name (A → Z)"),
)

if sort_option == "Coverage (high → low)":
    df_sorted = df.sort_values("coverage", ascending=False)
elif sort_option == "Coverage (low → high)":
    df_sorted = df.sort_values("coverage", ascending=True)
else:
    df_sorted = df.sort_values("file", ascending=True)

# --- Charts row ---
col_chart1, col_chart2 = st.columns([2, 1])

with col_chart1:
    st.subheader("Coverage by File")
    fig_bar = make_bar_figure(
        [FileCoverage(
    file=row["file"],
    coverage=row["coverage"],
    total=row["statements"],   # correct field name
    covered=row["covered"],
    missed_lines=[int(x) for x in row["missed_lines"].split(", ")] if row["missed_lines"] else []
)

         for _, row in df_sorted.assign(missed_lines=df_sorted["missed_lines"].apply(
             lambda s: [int(x) for x in s.split(", ")] if s else []
         )).iterrows()]
    )
    st.pyplot(fig_bar)

with col_chart2:
    st.subheader("Overall Coverage")
    fig_pie = make_overall_pie_figure(file_data)
    st.pyplot(fig_pie)

# --- Coverage table ---
st.subheader("Coverage Table")
st.dataframe(df_sorted[["file", "coverage", "statements", "covered", "missed_lines_count"]], use_container_width=True)

# --- Low coverage section ---
st.subheader("⚠ Low coverage files")

threshold = st.slider("Low coverage threshold (%)", 0, 100, 50)
low_cov = df_sorted[df_sorted["coverage"] < threshold]

if low_cov.empty:
    st.success("All files are above the selected threshold ✅")
else:
    st.error(f"{low_cov.shape[0]} file(s) below {threshold}% coverage")
    st.table(low_cov[["file", "coverage", "missed_lines_count"]])

# --- Missing lines inspector ---
st.subheader("🔍 Inspect missing lines for a file")

file_choice = st.selectbox("Select file", df_sorted["file"].tolist())

selected_row = df[df["file"] == file_choice].iloc[0]
missing = selected_row["missed_lines"]

if not missing:
    st.success("This file has 100% line coverage 🎉")
else:
    st.write("Missing line numbers:")
    st.code(missing, language="text")

# --- Export buttons ---
st.subheader("⬇ Export coverage data")

csv_data = df_sorted.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download as CSV",
    data=csv_data,
    file_name="coverage_report.csv",
    mime="text/csv",
)

# Excel
buffer = io.BytesIO()
with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
    df_sorted.to_excel(writer, index=False, sheet_name="Coverage")
excel_data = buffer.getvalue()

st.download_button(
    label="Download as Excel (.xlsx)",
    data=excel_data,
    file_name="coverage_report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
)
