import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

os.makedirs("reports", exist_ok=True)

# ── Chart 1: Top 10 Inventors ─────────────────────────────
print("Creating Top Inventors chart...")
inv = pd.read_csv("reports/top_inventors.csv").head(10)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.barh(inv["name"][::-1], inv["patent_count"][::-1], color="steelblue")

# Add value labels on bars
for bar in bars:
    width = bar.get_width()
    ax.text(width + 50, bar.get_y() + bar.get_height()/2,
            f"{int(width):,}", va="center", fontsize=9)

ax.set_xlabel("Number of Patents", fontsize=11)
ax.set_title("Top 10 Inventors by Patent Count (1976–2025)", fontsize=13, fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
plt.tight_layout()
plt.savefig("reports/top_inventors.png", dpi=150)
plt.close()
print("  ✓ Saved reports/top_inventors.png")


# ── Chart 2: Top 10 Companies ─────────────────────────────
print("Creating Top Companies chart...")
comp = pd.read_csv("reports/top_companies.csv").head(10)

# Shorten long company names
comp["short_name"] = comp["name"].str[:35]

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.barh(comp["short_name"][::-1], comp["patent_count"][::-1], color="darkorange")

for bar in bars:
    width = bar.get_width()
    ax.text(width + 1000, bar.get_y() + bar.get_height()/2,
            f"{int(width):,}", va="center", fontsize=9)

ax.set_xlabel("Number of Patents", fontsize=11)
ax.set_title("Top 10 Companies by Patent Count (1976–2025)", fontsize=13, fontweight="bold")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
plt.tight_layout()
plt.savefig("reports/top_companies.png", dpi=150)
plt.close()
print("  ✓ Saved reports/top_companies.png")


# ── Chart 3: Patents Per Year (Line Chart) ────────────────
print("Creating Patents Per Year chart...")
yearly = pd.read_csv("reports/patents_per_year.csv")

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(yearly["year"], yearly["patent_count"],
        color="green", linewidth=2, marker="o", markersize=3)
ax.fill_between(yearly["year"], yearly["patent_count"], alpha=0.1, color="green")

ax.set_xlabel("Year", fontsize=11)
ax.set_ylabel("Patents Filed", fontsize=11)
ax.set_title("Global Patent Filings Over Time (1976–2025)", fontsize=13, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax.set_xticks(range(1976, 2026, 5))
ax.tick_params(axis="x", rotation=45)
ax.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("reports/patents_per_year.png", dpi=150)
plt.close()
print("  ✓ Saved reports/patents_per_year.png")


# ── Chart 4: Top Inventors – Pie Chart ────────────────────
print("Creating Top Inventors pie chart...")
inv = pd.read_csv("reports/top_inventors.csv").head(8)
others = pd.read_csv("reports/top_inventors.csv").iloc[8:]["patent_count"].sum()
labels = list(inv["name"]) + ["Others (top inventors)"]
sizes  = list(inv["patent_count"]) + [others]

fig, ax = plt.subplots(figsize=(10, 7))
wedges, texts, autotexts = ax.pie(
    sizes, labels=labels, autopct="%1.1f%%",
    startangle=140, pctdistance=0.82,
    colors=plt.cm.Set3.colors
)
for text in autotexts:
    text.set_fontsize(8)
ax.set_title("Patent Share – Top 8 Inventors vs Others", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.savefig("reports/inventors_pie.png", dpi=150)
plt.close()
print("  ✓ Saved reports/inventors_pie.png")


# ── Chart 5: Decade Comparison Bar Chart ─────────────────
print("Creating Decade Comparison chart...")
yearly = pd.read_csv("reports/patents_per_year.csv")
yearly["decade"] = (yearly["year"] // 10) * 10
decade_totals = yearly.groupby("decade")["patent_count"].sum().reset_index()
decade_totals["label"] = decade_totals["decade"].astype(str) + "s"

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(decade_totals["label"], decade_totals["patent_count"],
              color="mediumpurple", edgecolor="white")

for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, height + 10000,
            f"{int(height):,}", ha="center", fontsize=9)

ax.set_xlabel("Decade", fontsize=11)
ax.set_ylabel("Total Patents", fontsize=11)
ax.set_title("Total Patents per Decade (1976–2025)", fontsize=13, fontweight="bold")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("reports/patents_per_decade.png", dpi=150)
plt.close()
print("  ✓ Saved reports/patents_per_decade.png")

print("\n✅ All charts saved to reports/ folder!")