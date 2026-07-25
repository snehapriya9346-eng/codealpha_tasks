import os
import pandas as pd
import matplotlib.pyplot as plt

# File paths setup
DATA_PATH = "books_dataset.csv"
OUTPUT_DIR = "report"

REPORT_PATH = os.path.join(OUTPUT_DIR, "Sentiment_Report.txt")
CSV_PATH = os.path.join(OUTPUT_DIR, "books_with_sentiment.csv")
CHART_PATH = os.path.join(OUTPUT_DIR, "Sentiment_Distribution.png")

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load dataset
if not os.path.exists(DATA_PATH):
    print(f"Error: {DATA_PATH} not found!")
    exit()

df = pd.read_csv(DATA_PATH)

# Clean and rename columns
df.rename(columns={
    "title": "Title",
    "price_gbp": "Price",
    "availability": "Availability",
    "rating": "Rating",
    "url": "URL"
}, inplace=True)

# Process Price & Rating
df["Price"] = pd.to_numeric(df["Price"].astype(str).str.replace(r"[^\d.]", "", regex=True), errors="coerce")

# Convert text ratings to numbers if needed
rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
df["Rating"] = df["Rating"].replace(rating_map)
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

# Sentiment classification
def get_sentiment(rating):
    if rating >= 4:
        return "Positive"
    elif rating == 3:
        return "Neutral"
    return "Negative"

df["Sentiment"] = df["Rating"].apply(get_sentiment)

# Summary stats
total_books = len(df)
positive = (df["Sentiment"] == "Positive").sum()
neutral = (df["Sentiment"] == "Neutral").sum()
negative = (df["Sentiment"] == "Negative").sum()

sentiment_pct = (df["Sentiment"].value_counts(normalize=True) * 100).round(2)
price_summary = df.groupby("Sentiment")["Price"].mean().round(2)

positive_books = df[df["Sentiment"] == "Positive"]
highest_price_pos = positive_books.loc[positive_books["Price"].idxmax()] if not positive_books.empty else None

print("--- BOOK SENTIMENT SUMMARY ---")
print(f"Total: {total_books} | Positive: {positive} | Neutral: {neutral} | Negative: {negative}\n")
print("Percentages:\n", sentiment_pct)
print("\nAvg Price by Sentiment:\n", price_summary)

# Save updated dataset
df.to_csv(CSV_PATH, index=False)

# Plot distribution
plt.figure(figsize=(8, 5))
colors = ["#4CAF50", "#FFC107", "#F44336"]
order = ["Positive", "Neutral", "Negative"]

counts = df["Sentiment"].value_counts().reindex(order)
bars = plt.bar(counts.index, counts.values, color=colors)

plt.title("Book Sentiment Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Sentiment")
plt.ylabel("Count")

for bar in bars:
    height = bar.get_height()
    if pd.notna(height):
        plt.text(bar.get_x() + bar.get_width()/2, height + 3, int(height), ha="center", fontweight="bold")

plt.tight_layout()
plt.savefig(CHART_PATH, dpi=300)
plt.show()

# Export text report
report_text = f"""BOOK SENTIMENT ANALYSIS REPORT
==============================
Dataset: {DATA_PATH}
Total Books: {total_books}

Counts:
- Positive: {positive}
- Neutral: {neutral}
- Negative: {negative}

Percentage Breakdown:
{sentiment_pct.to_string()}

Average Price by Sentiment:
{price_summary.to_string()}

Highest Priced Positive Book:
Title: {highest_price_pos['Title'] if highest_price_pos is not None else 'N/A'}
Price: £{highest_price_pos['Price'] if highest_price_pos is not None else 'N/A'}
"""

with open(REPORT_PATH, "w", encoding="utf-8") as f:
    f.write(report_text)

print("\nTask 4 executed and outputs saved to /report folder.")