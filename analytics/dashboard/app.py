import streamlit as st
import pandas as pd

st.title("SmartFarm — Tableau de bord agricole")

df = pd.read_csv("data/processed/clean_data.csv")

st.subheader("Données traitées")
st.dataframe(df)

st.subheader("Risque prédit par ML")
st.line_chart(df["risque_prédit"])