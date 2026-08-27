import streamlit as st
import pandas as pd
from rules import detect_anomalies

st.title("SmartFarm — Tableau de bord d'audit et de sécurité")

try:
    df = pd.read_csv("security/logs.csv")
    st.subheader("Logs des requêtes")
    st.dataframe(df)

    st.subheader("Détection des anomalies")
    df_anom = detect_anomalies()
    st.dataframe(df_anom)

    st.subheader("Graphique des accès par heure")
    df["hour"] = pd.to_datetime(df["timestamp"]).dt.hour
    st.bar_chart(df["hour"].value_counts())

    st.subheader("Tentatives d'attaque détectées")
    ataques = df_anom[df_anom["anomaly"] != ""]
    st.dataframe(ataques)

except FileNotFoundError:
    st.write("Aucun log pour le moment.")