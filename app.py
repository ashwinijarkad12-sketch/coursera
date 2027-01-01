from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(page_title="Coursera Audit", layout="wide")
st.title("Coursera E-Learning Audit Dashboard")

csv_path = Path(__file__).parent / "data" / "Coursera_Complete_Project_Data.csv"
df = pd.read_csv(csv_path, encoding="utf-8-sig")
st.write(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")

categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())
selected = st.selectbox("Category निवडा", categories)

filtered = df if selected == "All" else df[df["Category"] == selected]
st.dataframe(filtered, use_container_width=True)
