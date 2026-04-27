import sqlite3
import pandas as pd
import os

os.makedirs("reports", exist_ok=True)

conn = sqlite3.connect("patents.db")

# ── Q1: Top Inventors ─────────────────────────────────────
print("\n" + "="*50)
print("Q1: TOP 10 INVENTORS BY PATENT COUNT")
print("="*50)
q1 = """
    SELECT i.name, COUNT(r.patent_id) AS patent_count
    FROM relationships r
    JOIN inventors i ON r.inventor_id = i.inventor_id
    GROUP BY r.inventor_id
    ORDER BY patent_count DESC
    LIMIT 10;
"""
df_q1 = pd.read_sql_query(q1, conn)
print(df_q1.to_string(index=False))
df_q1.to_csv("reports/top_inventors.csv", index=False)
print("  ✓ Saved to reports/top_inventors.csv")


# ── Q2: Top Companies ─────────────────────────────────────
print("\n" + "="*50)
print("Q2: TOP 10 COMPANIES BY PATENT COUNT")
print("="*50)
q2 = """
    SELECT c.name, COUNT(r.patent_id) AS patent_count
    FROM relationships r
    JOIN companies c ON r.company_id = c.company_id
    WHERE r.company_id IS NOT NULL
    GROUP BY r.company_id
    ORDER BY patent_count DESC
    LIMIT 10;
"""
df_q2 = pd.read_sql_query(q2, conn)
print(df_q2.to_string(index=False))
df_q2.to_csv("reports/top_companies.csv", index=False)
print("  ✓ Saved to reports/top_companies.csv")


# ── Q3: Patents by Country ────────────────────────────────
print("\n" + "="*50)
print("Q3: TOP 10 COUNTRIES BY PATENT COUNT")
print("="*50)
q3 = """
    SELECT i.country, COUNT(r.patent_id) AS patent_count
    FROM relationships r
    JOIN inventors i ON r.inventor_id = i.inventor_id
    WHERE i.country IS NOT NULL
    GROUP BY i.country
    ORDER BY patent_count DESC
    LIMIT 10;
"""
df_q3 = pd.read_sql_query(q3, conn)
print(df_q3.to_string(index=False))
df_q3.to_csv("reports/country_trends.csv", index=False)
print("  ✓ Saved to reports/country_trends.csv")


# ── Q4: Patents Per Year ──────────────────────────────────
print("\n" + "="*50)
print("Q4: PATENTS FILED PER YEAR")
print("="*50)
q4 = """
    SELECT year, COUNT(*) AS patent_count
    FROM patents
    WHERE year IS NOT NULL
    GROUP BY year
    ORDER BY year;
"""
df_q4 = pd.read_sql_query(q4, conn)
print(df_q4.to_string(index=False))
df_q4.to_csv("reports/patents_per_year.csv", index=False)
print("  ✓ Saved to reports/patents_per_year.csv")


# ── Q5: JOIN Query ────────────────────────────────────────
print("\n" + "="*50)
print("Q5: PATENTS WITH INVENTORS AND COMPANIES (sample)")
print("="*50)
q5 = """
    SELECT 
        p.patent_id,
        p.title,
        p.year,
        i.name AS inventor,
        c.name AS company
    FROM patents p
    JOIN relationships r  ON p.patent_id  = r.patent_id
    JOIN inventors i      ON r.inventor_id = i.inventor_id
    LEFT JOIN companies c ON r.company_id  = c.company_id
    LIMIT 20;
"""
df_q5 = pd.read_sql_query(q5, conn)
print(df_q5.to_string(index=False))


# ── Q6: CTE Query ─────────────────────────────────────────
print("\n" + "="*50)
print("Q6: CTE — TOP INVENTOR PER YEAR")
print("="*50)
q6 = """
    WITH inventor_year_counts AS (
        SELECT 
            i.name,
            p.year,
            COUNT(r.patent_id) AS patent_count
        FROM relationships r
        JOIN inventors i ON r.inventor_id = i.inventor_id
        JOIN patents p   ON r.patent_id   = p.patent_id
        WHERE p.year IS NOT NULL
        GROUP BY r.inventor_id, p.year
    ),
    ranked AS (
        SELECT *,
            ROW_NUMBER() OVER (
                PARTITION BY year ORDER BY patent_count DESC
            ) AS rank_in_year
        FROM inventor_year_counts
    )
    SELECT name, year, patent_count
    FROM ranked
    WHERE rank_in_year = 1
    ORDER BY year DESC
    LIMIT 20;
"""
df_q6 = pd.read_sql_query(q6, conn)
print(df_q6.to_string(index=False))


# ── Q7: Ranking Window Function ───────────────────────────
print("\n" + "="*50)
print("Q7: INVENTOR GLOBAL RANKINGS (WINDOW FUNCTION)")
print("="*50)
q7 = """
    SELECT
        i.name,
        COUNT(r.patent_id) AS patent_count,
        RANK() OVER (ORDER BY COUNT(r.patent_id) DESC) AS global_rank,
        DENSE_RANK() OVER (ORDER BY COUNT(r.patent_id) DESC) AS dense_rank
    FROM relationships r
    JOIN inventors i ON r.inventor_id = i.inventor_id
    GROUP BY r.inventor_id
    ORDER BY global_rank
    LIMIT 20;
"""
df_q7 = pd.read_sql_query(q7, conn)
print(df_q7.to_string(index=False))

conn.close()
print("\n✅ All queries completed!")