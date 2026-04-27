import pandas as pd

files = {
    "g_patent.tsv": "data/raw/g_patent.tsv",
    "g_inventor_not_disambiguated.tsv": "data/raw/g_inventor_not_disambiguated.tsv",
    "g_assignee_disambiguated.tsv": "data/raw/g_assignee_disambiguated.tsv",
    "g_persistent_inventor.tsv": "data/raw/g_persistent_inventor.tsv",
    "g_persistent_assignee.tsv": "data/raw/g_persistent_assignee.tsv",
}

for name, path in files.items():
    print(f"\n{'='*50}")
    print(f"FILE: {name}")
    print(f"{'='*50}")
    try:
        df = pd.read_csv(path, sep="\t", nrows=3, low_memory=False)
        print("COLUMNS:", df.columns.tolist())
        print(df.head(3))
    except Exception as e:
        print(f"ERROR: {e}")

print("\n✅ Done checking columns!")