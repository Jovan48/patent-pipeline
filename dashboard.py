import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import json

# ── Page Config ───────────────────────────────────────────
st.set_page_config(
    page_title="Global Patent Intelligence",
    page_icon="🔬",
    layout="wide"
)

# ── Load Data ─────────────────────────────────────────────
@st.cache_data
def load_data():
    conn = sqlite3.connect("patents.db")
    total      = pd.read_sql_query("SELECT COUNT(*) AS n FROM patents", conn).iloc[0]["n"]
    yearly     = pd.read_sql_query("SELECT year, COUNT(*) AS cnt FROM patents WHERE year IS NOT NULL GROUP BY year ORDER BY year", conn)
    conn.close()
    inventors  = pd.read_csv("reports/top_inventors.csv")
    companies  = pd.read_csv("reports/top_companies.csv")
    with open("reports/report.json") as f:
        report = json.load(f)
    return total, yearly, inventors, companies, report

total, yearly, inventors, companies, report = load_data()

# ── Header ────────────────────────────────────────────────
st.title("🔬 Global Patent Intelligence Dashboard")
st.markdown("**Data source:** USPTO PatentsView | **Coverage:** 1976 – 2025")
st.divider()

# ── KPI Metrics ───────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
col1.metric("📄 Total Patents",   f"{total:,}")
col2.metric("👥 Total Inventors", "4,294,032")
col3.metric("🏢 Total Companies", "516,032")
col4.metric("📅 Year Range",      "1976 – 2025")

st.divider()

# ── Row 1: Inventors + Companies ──────────────────────────
col1, col2 = st.columns(2)

with col1:
    st.subheader("🏆 Top 10 Inventors")
    n_inv = st.slider("Show top N inventors", 5, 20, 10, key="inv_slider")
    df_inv = inventors.head(n_inv)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(df_inv["name"][::-1], df_inv["patent_count"][::-1], color="steelblue")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax.set_xlabel("Patent Count")
    ax.set_title(f"Top {n_inv} Inventors")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.dataframe(df_inv, use_container_width=True, hide_index=True)

with col2:
    st.subheader("🏢 Top 10 Companies")
    n_comp = st.slider("Show top N companies", 5, 20, 10, key="comp_slider")
    df_comp = companies.head(n_comp).copy()
    df_comp["short_name"] = df_comp["name"].str[:30]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.barh(df_comp["short_name"][::-1], df_comp["patent_count"][::-1], color="darkorange")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
    ax.set_xlabel("Patent Count")
    ax.set_title(f"Top {n_comp} Companies")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.dataframe(df_comp[["name", "patent_count"]], use_container_width=True, hide_index=True)

st.divider()

# ── Row 2: Patents Over Time ───────────────────────────────
st.subheader("📅 Patent Filings Over Time")

year_min, year_max = st.select_slider(
    "Select year range",
    options=sorted(yearly["year"].dropna().astype(int).tolist()),
    value=(1976, 2025)
)

filtered = yearly[(yearly["year"] >= year_min) & (yearly["year"] <= year_max)]

fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(filtered["year"], filtered["cnt"], color="green", linewidth=2, marker="o", markersize=3)
ax.fill_between(filtered["year"], filtered["cnt"], alpha=0.1, color="green")
ax.set_xlabel("Year")
ax.set_ylabel("Patents Filed")
ax.set_title(f"Patent Filings {year_min}–{year_max}")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
st.pyplot(fig)
plt.close()

st.divider()

# ── Row 3: Decade Totals ──────────────────────────────────
st.subheader("📊 Total Patents per Decade")

yearly["decade"] = (yearly["year"] // 10) * 10
decade_totals = yearly.groupby("decade")["cnt"].sum().reset_index()
decade_totals["label"] = decade_totals["decade"].astype(str) + "s"

fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(decade_totals["label"], decade_totals["cnt"], color="mediumpurple", edgecolor="white")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax.set_xlabel("Decade")
ax.set_ylabel("Total Patents")
ax.set_title("Patents per Decade")
ax.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
st.pyplot(fig)
plt.close()

st.divider()

# ── Row 4: Raw Data Explorer ──────────────────────────────
st.subheader("🔍 Data Explorer")
tab1, tab2 = st.tabs(["Top Inventors", "Top Companies"])

with tab1:
    st.dataframe(inventors, use_container_width=True, hide_index=True)
    st.download_button("⬇️ Download CSV", inventors.to_csv(index=False),
                       "top_inventors.csv", "text/csv")

with tab2:
    st.dataframe(companies, use_container_width=True, hide_index=True)
    st.download_button("⬇️ Download CSV", companies.to_csv(index=False),
                       "top_companies.csv", "text/csv")

st.divider()
st.caption("Built with Python · pandas · SQLite · Streamlit | Data: USPTO PatentsView")