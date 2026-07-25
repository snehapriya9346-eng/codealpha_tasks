import os
import pandas as pd
import logging

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s : %(message)s"
)

# Paths Configuration
DATA_PATH = "books_dataset.csv"
REPORT_DIR = "report"
REPORT_PATH = os.path.join(REPORT_DIR, "EDA_Report.txt")

# Ensure output directory exists
os.makedirs(REPORT_DIR, exist_ok=True)

# Load Dataset
try:
    df = pd.read_csv(DATA_PATH)
    logging.info("Dataset loaded successfully.")
except FileNotFoundError:
    logging.error(f"File '{DATA_PATH}' not found! Run your scraper first.")
    exit(1)

# ==========================================================
# Data Cleaning & Normalization
# ==========================================================

# 1. Rename columns to match expected casing in the script
df = df.rename(columns={
    "title": "Title",
    "price_gbp": "Price",
    "availability": "Availability",
    "rating": "Rating",
    "url": "URL"
})

# 2. Clean 'Price' column (removes 'Â', '£', and extra spaces, then converts to float)
df["Price"] = df["Price"].astype(str).str.replace(r"[^\d.]", "", regex=True)
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

# Display First 5 Rows
print("\nFirst 5 Rows of Dataset:\n")
print(df.head())

# ==========================================================
# Dataset Information
# ==========================================================

print("\n================ DATASET INFORMATION ================\n")

print("Shape of Dataset:")
print(df.shape)

print("\nColumn Names:")
print(list(df.columns))

print("\nData Types:")
print(df.dtypes)

print("\nDetailed Information:")
df.info()

# ==========================================================
# Missing Values Analysis
# ==========================================================

print("\n================ MISSING VALUES ================\n")

missing_values = df.isnull().sum()
print(missing_values)
print("\nTotal Missing Values :", missing_values.sum())

# ==========================================================
# Descriptive Statistics
# ==========================================================

print("\n================ PRICE STATISTICS ================\n")

print(f"Average Price       : £{df['Price'].mean():.2f}")
print(f"Maximum Price       : £{df['Price'].max():.2f}")
print(f"Minimum Price       : £{df['Price'].min():.2f}")
print(f"Median Price        : £{df['Price'].median():.2f}")
print(f"Standard Deviation  : £{df['Price'].std():.2f}")

# ==========================================================
# Rating Analysis
# ==========================================================

print("\n================ RATING ANALYSIS ================\n")

rating_counts = df["Rating"].value_counts()
print(rating_counts)

print("\nMost Common Rating :", rating_counts.idxmax())
print("Number of Books    :", rating_counts.max())

# ==========================================================
# Availability Analysis
# ==========================================================

print("\n================ AVAILABILITY ANALYSIS ================\n")

availability_counts = df["Availability"].value_counts()
print(availability_counts)

# ==========================================================
# Most Expensive and Cheapest Books
# ==========================================================

print("\n================ BOOK PRICE ANALYSIS ================\n")

most_expensive = df.loc[df["Price"].idxmax()]
print("Most Expensive Book")
print("-------------------")
print("Title :", most_expensive["Title"])
print("Price : £", most_expensive["Price"])

cheapest = df.loc[df["Price"].idxmin()]
print("\nCheapest Book")
print("--------------")
print("Title :", cheapest["Title"])
print("Price : £", cheapest["Price"])

# ==========================================================
# Save EDA Summary Report
# ==========================================================

report = f"""
================ EDA SUMMARY ================

Dataset Shape : {df.shape}

Columns :
{list(df.columns)}

Missing Values :
{df.isnull().sum()}

Average Price : £{df['Price'].mean():.2f}
Maximum Price : £{df['Price'].max():.2f}
Minimum Price : £{df['Price'].min():.2f}
Median Price  : £{df['Price'].median():.2f}

Rating Distribution :
{rating_counts}

Availability :
{availability_counts}

Most Expensive Book :
{most_expensive['Title']}
Price : £{most_expensive['Price']}

Cheapest Book :
{cheapest['Title']}
Price : £{cheapest['Price']}
"""

with open(REPORT_PATH, "w", encoding="utf-8") as file:
    file.write(report)

print(f"\nINFO : EDA Report saved successfully to {REPORT_PATH}")