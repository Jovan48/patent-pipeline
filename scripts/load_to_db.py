import sqlite3
import pandas as pd

DB = "patents.db"

# Create tables from schema
print("Creating database schema...")
with open("sql/schema.sql", "r") as f:
    schema = f.read()

conn = sqlite3.connect(DB)
conn.executescript(schema)
conn.commit()
print("✓ Schema created")

# ── Load Patents ──────────────────────────────────────────
print("Loading patents...")
df = pd.read_csv("data/clean/clean_patents.csv", low_memory=False)
df.to_sql("patents", conn, if_exists="append", index=False, chunksize=50000)
print(f"  ✓ {len(df):,} patents inserted")

# ── Load Inventors ────────────────────────────────────────
print("Loading inventors...")
df = pd.read_csv("data/clean/clean_inventors.csv", low_memory=False)
df.to_sql("inventors", conn, if_exists="append", index=False, chunksize=50000)
print(f"  ✓ {len(df):,} inventors inserted")

# ── Load Companies ────────────────────────────────────────
print("Loading companies...")
df = pd.read_csv("data/clean/clean_companies.csv", low_memory=False)
df.to_sql("companies", conn, if_exists="append", index=False, chunksize=50000)
print(f"  ✓ {len(df):,} companies inserted")

# ── Load Relationships in chunks (very large file) ────────
print("Loading relationships (this will take a few minutes)...")
chunk_num = 0
total_rows = 0
for chunk in pd.read_csv("data/clean/clean_relationships.csv",
                          low_memory=False, chunksize=500000):
    chunk.to_sql("relationships", conn, if_exists="append", index=False)
    total_rows += len(chunk)
    chunk_num += 1
    print(f"  chunk {chunk_num} done — {total_rows:,} rows so far...")

conn.close()
print(f"\n✅ Database ready! Total relationship rows: {total_rows:,}")