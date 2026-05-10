# save as create_samples.py in your patent-pipeline folder
import pandas as pd
import os

os.makedirs("data/samples", exist_ok=True)

print("Creating samples...")

df = pd.read_csv("data/clean/clean_patents.csv", low_memory=False)
df.head(10000).to_csv("data/samples/sample_patents.csv", index=False)
print("  ✓ sample_patents.csv (10,000 rows)")

df = pd.read_csv("data/clean/clean_inventors.csv", low_memory=False)
df.head(10000).to_csv("data/samples/sample_inventors.csv", index=False)
print("  ✓ sample_inventors.csv (10,000 rows)")

df = pd.read_csv("data/clean/clean_relationships.csv", low_memory=False)
df.head(10000).to_csv("data/samples/sample_relationships.csv", index=False)
print("  ✓ sample_relationships.csv (10,000 rows)")

# companies is small enough to push fully
df = pd.read_csv("data/clean/clean_companies.csv", low_memory=False)
df.to_csv("data/samples/clean_companies.csv", index=False)
print("  ✓ clean_companies.csv (full)")

print("\n✅ Done!")