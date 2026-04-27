import pandas as pd
import os

os.makedirs("data/clean", exist_ok=True)

# ── PATENTS ──────────────────────────────────────────────
print("Cleaning patents...")
patents = pd.read_csv("data/raw/g_patent.tsv", sep="\t", low_memory=False)

patents = patents[["patent_id", "patent_title", "patent_date"]]
patents.columns = ["patent_id", "title", "filing_date"]

patents["filing_date"] = pd.to_datetime(patents["filing_date"], errors="coerce")
patents["year"] = patents["filing_date"].dt.year
patents["abstract"] = None  # no abstract in this dataset

patents = patents[["patent_id", "title", "abstract", "filing_date", "year"]]
patents.dropna(subset=["patent_id", "title"], inplace=True)
patents.drop_duplicates(subset="patent_id", inplace=True)

patents.to_csv("data/clean/clean_patents.csv", index=False)
print(f"  ✓ {len(patents):,} patents saved")


# ── INVENTORS ────────────────────────────────────────────
print("Cleaning inventors...")
inventors = pd.read_csv("data/raw/g_inventor_not_disambiguated.tsv", sep="\t", low_memory=False)

inventors = inventors[["inventor_id", "raw_inventor_name_first", "raw_inventor_name_last"]]
inventors.columns = ["inventor_id", "first_name", "last_name"]

inventors["name"] = inventors["first_name"].fillna("") + " " + inventors["last_name"].fillna("")
inventors["name"] = inventors["name"].str.strip()

# Remove rows where name is empty after combining
inventors = inventors[inventors["name"] != ""]
inventors["country"] = None

inventors = inventors[["inventor_id", "name", "country"]]
inventors.dropna(subset=["inventor_id"], inplace=True)
inventors.drop_duplicates(subset="inventor_id", inplace=True)

inventors.to_csv("data/clean/clean_inventors.csv", index=False)
print(f"  ✓ {len(inventors):,} inventors saved")


# ── COMPANIES ────────────────────────────────────────────
print("Cleaning companies...")
companies = pd.read_csv("data/raw/g_assignee_disambiguated.tsv", sep="\t", low_memory=False)

companies = companies[["assignee_id", "disambig_assignee_organization"]]
companies.columns = ["company_id", "name"]

companies.dropna(subset=["company_id", "name"], inplace=True)
companies.drop_duplicates(subset="company_id", inplace=True)

companies.to_csv("data/clean/clean_companies.csv", index=False)
print(f"  ✓ {len(companies):,} companies saved")


# ── RELATIONSHIPS ─────────────────────────────────────────
print("Cleaning relationships...")

# Read persistent inventor in chunks (file is too large for memory)
print("  Reading persistent inventor file in chunks...")
inv_chunks = []
chunk_num = 0
for chunk in pd.read_csv("data/raw/g_persistent_inventor.tsv", sep="\t",
                          low_memory=False, chunksize=500000):
    chunk = chunk[["patent_id", "disamb_inventor_id_20251231"]]
    chunk.columns = ["patent_id", "inventor_id"]
    chunk.dropna(subset=["inventor_id"], inplace=True)
    inv_chunks.append(chunk)
    chunk_num += 1
    print(f"    chunk {chunk_num} done...")

pat_inv = pd.concat(inv_chunks, ignore_index=True)
print(f"  ✓ {len(pat_inv):,} inventor relationships loaded")

# Read persistent assignee in chunks
print("  Reading persistent assignee file in chunks...")
asg_chunks = []
chunk_num = 0
for chunk in pd.read_csv("data/raw/g_persistent_assignee.tsv", sep="\t",
                          low_memory=False, chunksize=500000):
    chunk = chunk[["patent_id", "disamb_assignee_id_20251231"]]
    chunk.columns = ["patent_id", "company_id"]
    chunk.dropna(subset=["company_id"], inplace=True)
    asg_chunks.append(chunk)
    chunk_num += 1
    print(f"    chunk {chunk_num} done...")

pat_asg = pd.concat(asg_chunks, ignore_index=True)
print(f"  ✓ {len(pat_asg):,} assignee relationships loaded")

# Merge both
print("  Merging...")
relationships = pat_inv.merge(pat_asg, on="patent_id", how="left")
relationships.dropna(subset=["patent_id", "inventor_id"], inplace=True)
relationships.drop_duplicates(inplace=True)

relationships.to_csv("data/clean/clean_relationships.csv", index=False)
print(f"  ✓ {len(relationships):,} relationship rows saved")

print("\n✅ All data cleaned!")