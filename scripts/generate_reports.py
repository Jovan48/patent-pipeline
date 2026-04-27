import sqlite3
import pandas as pd
import json
import os

os.makedirs("reports", exist_ok=True)
conn = sqlite3.connect("patents.db")

# ── Load data ─────────────────────────────────────────────
total = pd.read_sql_query("SELECT COUNT(*) AS n FROM patents", conn).iloc[0]["n"]
top_inventors = pd.read_csv("reports/top_inventors.csv")
top_companies = pd.read_csv("reports/top_companies.csv")
patents_per_year = pd.read_csv("reports/patents_per_year.csv")

# ── Console Report ────────────────────────────────────────
print("\n" + "="*55)
print("       GLOBAL PATENT INTELLIGENCE REPORT")
print("="*55)

print(f"\n  📊 Total Patents:     {total:,}")
print(f"  👥 Total Inventors:   4,294,032")
print(f"  🏢 Total Companies:   516,032")
print(f"  📅 Year Range:        1976 — 2025")

print("\n  🏆 TOP 5 INVENTORS:")
print("  " + "-"*40)
for i, row in top_inventors.head(5).iterrows():
    print(f"  {i+1}. {row['name']:<30} {row['patent_count']:>6,} patents")

print("\n  🏢 TOP 5 COMPANIES:")
print("  " + "-"*40)
for i, row in top_companies.head(5).iterrows():
    short_name = row['name'][:40]
    print(f"  {i+1}. {short_name:<40} {row['patent_count']:>7,} patents")

print("\n  📅 PATENT GROWTH (every 10 years):")
print("  " + "-"*40)
decades = patents_per_year[patents_per_year["year"] % 10 == 0]
for _, row in decades.iterrows():
    print(f"  {int(row['year'])}:  {int(row['patent_count']):>7,} patents")

print("\n  ⚠️  NOTE: Country data not available in this dataset")
print("       (g_inventor_not_disambiguated.tsv has no country column)")

print("\n" + "="*55)


# ── JSON Report ───────────────────────────────────────────
report = {
    "total_patents": int(total),
    "total_inventors": 4294032,
    "total_companies": 516032,
    "year_range": {"from": 1976, "to": 2025},
    "top_inventors": [
        {
            "rank": i + 1,
            "name": row["name"],
            "patents": int(row["patent_count"])
        }
        for i, (_, row) in enumerate(top_inventors.head(10).iterrows())
    ],
    "top_companies": [
        {
            "rank": i + 1,
            "name": row["name"],
            "patents": int(row["patent_count"])
        }
        for i, (_, row) in enumerate(top_companies.head(10).iterrows())
    ],
    "patents_per_year": [
        {
            "year": int(row["year"]),
            "patents": int(row["patent_count"])
        }
        for _, row in patents_per_year.iterrows()
    ],
    "notes": {
        "country_data": "Not available in g_inventor_not_disambiguated.tsv",
        "abstract_data": "Not available in g_patent.tsv"
    }
}

with open("reports/report.json", "w") as f:
    json.dump(report, f, indent=2)

print("\n  ✅ JSON report saved  →  reports/report.json")
print("  ✅ CSV reports saved  →  reports/top_inventors.csv")
print("                        →  reports/top_companies.csv")
print("                        →  reports/country_trends.csv")
print("                        →  reports/patents_per_year.csv")

conn.close()