import zipfile
import os

raw_dir = "data/raw"

zip_files = [
    "g_patent.tsv.zip",
    "g_assignee_disambiguated.tsv.zip",
    "g_inventor_not_disambiguated.tsv.zip",
    "g_persistent_assignee.tsv.zip",
    "g_persistent_inventor.tsv.zip",
]

for file in zip_files:
    filepath = os.path.join(raw_dir, file)
    if os.path.exists(filepath):
        print(f"Unzipping {file}...")
        with zipfile.ZipFile(filepath, "r") as z:
            z.extractall(raw_dir)
        print(f"  ✓ Done")
    else:
        print(f"  ✗ Not found: {file}")

print("\n✅ All files unzipped!")