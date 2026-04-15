from __future__ import annotations

import sqlite3

import pandas as pd
import plotly.express as px
import streamlit as st

from utils import DB_PATH, TABLE_NAME

st.set_page_config(page_title="Game KPI Dashboard", layout="wide")
st.title("Game KPI Dashboard")
st.caption("Tableau de bord simple pour visualiser des KPI à partir d'un pipeline de données jeux vidéo.")


@st.cache_data
def load_data() -> pd.DataFrame:
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(f"SELECT * FROM {TABLE_NAME}", conn)


try:
    df = load_data()
except Exception:
    st.error("Base de données introuvable. Exécute d'abord : python src/run_pipeline.py --use-sample")
    st.stop()

stores = st.multiselect("Filtrer par magasin", sorted(df["storeName"].dropna().unique()), default=sorted(df["storeName"].dropna().unique()))
filtered = df[df["storeName"].isin(stores)].copy()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Nombre d'offres", len(filtered))
col2.metric("Prix moyen", f"${filtered['salePrice'].mean():.2f}")
col3.metric("Économie moyenne", f"{filtered['savings'].mean():.1f}%")
col4.metric("Note Steam moyenne", f"{filtered['steamRatingPercent'].fillna(0).mean():.1f}")

st.subheader("Top deals")
st.dataframe(
    filtered[["title", "storeName", "salePrice", "normalPrice", "savings", "steamRatingPercent"]]
    .sort_values(by="savings", ascending=False)
    .head(15),
    use_container_width=True,
)

left, right = st.columns(2)
with left:
    fig_store = px.bar(
        filtered.groupby("storeName", as_index=False)["title"].count().rename(columns={"title": "dealCount"}),
        x="storeName",
        y="dealCount",
        title="Nombre d'offres par magasin",
    )
    st.plotly_chart(fig_store, use_container_width=True)

with right:
    fig_bucket = px.histogram(
        filtered,
        x="priceBucket",
        title="Répartition des offres par tranche de prix",
    )
    st.plotly_chart(fig_bucket, use_container_width=True)

st.subheader("Top jeux par note")
st.dataframe(
    filtered.sort_values(by="steamRatingPercent", ascending=False)[["title", "storeName", "steamRatingPercent", "salePrice"]].head(10),
    use_container_width=True,
)
