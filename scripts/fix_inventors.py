# save this as scripts/fix_inventors.py
import pandas as pd

print("Re-cleaning inventors...")
inventors = pd.read_csv("data/raw/g_inventor_not_disambiguated.tsv", sep="\t", low_memory=False)

inventors = inventors[["inventor_id", "raw_inventor_name_first", "raw_inventor_name_last"]]
inventors.columns = ["inventor_id", "first_name", "last_name"]

inventors["name"] = inventors["first_name"].fillna("") + " " + inventors["last_name"].fillna("")
inventors["name"] = inventors["name"].str.strip()

# Remove rows where name is empty
inventors = inventors[inventors["name"] != ""]
inventors["country"] = None

inventors = inventors[["inventor_id", "name", "country"]]
inventors.dropna(subset=["inventor_id"], inplace=True)
inventors.drop_duplicates(subset="inventor_id", inplace=True)

inventors.to_csv("data/clean/clean_inventors.csv", index=False)
print(f"  ✓ {len(inventors):,} inventors saved")
print("✅ Done!")