import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================================
# Configuration
# ==========================================================

DATA_PATH = "books_dataset.csv"
OUTPUT_DIR = "report"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "Books_Dashboard.png")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Professional Style
plt.style.use("ggplot")
sns.set_theme(style="whitegrid")

# ==========================================================
# Load Dataset
# ==========================================================

df = pd.read_csv(DATA_PATH)

# Rename columns

df.rename(columns={
    "title":"Title",
    "price_gbp":"Price",
    "availability":"Availability",
    "rating":"Rating",
    "url":"URL"
}, inplace=True)

# Clean Price

df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace(r"[^\d.]", "", regex=True)
    .astype(float)
)

# ==========================================================
# Summary Statistics
# ==========================================================

total_books = len(df)
avg_price = df["Price"].mean()
avg_rating = df["Rating"].mean()
highest = df.loc[df["Price"].idxmax()]
lowest = df.loc[df["Price"].idxmin()]

print("="*60)
print("BOOKS DATASET DASHBOARD")
print("="*60)
print(f"Total Books        : {total_books}")
print(f"Average Price      : £{avg_price:.2f}")
print(f"Average Rating     : {avg_rating:.2f}")
print(f"Highest Price Book : {highest['Title']}")
print(f"Lowest Price Book  : {lowest['Title']}")
print("="*60)

# ==========================================================
# Dashboard
# ==========================================================

fig = plt.figure(figsize=(18,12))

# ----------------------------------------------------------
# 1 Histogram
# ----------------------------------------------------------

plt.subplot(2,3,1)

sns.histplot(df["Price"], bins=20, kde=True, color="steelblue")

plt.title("Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Books")

# ----------------------------------------------------------
# 2 Rating Count
# ----------------------------------------------------------

plt.subplot(2,3,2)

sns.countplot(
    x="Rating",
    data=df,
    palette="viridis"
)

plt.title("Book Rating Distribution")

# ----------------------------------------------------------
# 3 Availability Pie
# ----------------------------------------------------------

plt.subplot(2,3,3)

availability = df["Availability"].value_counts()

plt.pie(
    availability,
    labels=availability.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Availability Status")

# ----------------------------------------------------------
# 4 Scatter Plot
# ----------------------------------------------------------

plt.subplot(2,3,4)

sns.scatterplot(
    data=df,
    x="Price",
    y="Rating",
    color="darkred"
)

plt.title("Price vs Rating")

# ----------------------------------------------------------
# 5 Box Plot
# ----------------------------------------------------------

plt.subplot(2,3,5)

sns.boxplot(
    data=df,
    x="Rating",
    y="Price",
    palette="Set2"
)

plt.title("Price by Rating")

# ----------------------------------------------------------
# 6 Heatmap
# ----------------------------------------------------------

plt.subplot(2,3,6)

corr = df[["Price","Rating"]].corr()

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    linewidths=.5
)

plt.title("Correlation Heatmap")

# ----------------------------------------------------------

plt.suptitle(
    "Books Dataset Visualization Dashboard",
    fontsize=18,
    fontweight="bold"
)

plt.tight_layout(rect=[0,0,1,0.96])

plt.savefig(OUTPUT_FILE,dpi=300)

plt.show()

print(f"\nDashboard saved successfully to:\n{OUTPUT_FILE}")