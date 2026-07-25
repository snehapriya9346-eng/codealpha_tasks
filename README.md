# CodeAlpha - Amazon Review Analytics Project

## 📌 Project Overview
This project is an end-to-end data analytics pipeline that scrapes book data from BooksToScrape, performs exploratory data analysis (EDA), builds interactive data visual dashboards, and carries out rating-based sentiment analysis.

## 🚀 Tasks Completed
- [x] **Task 1:** Web Scraping
- [x] **Task 2:** Exploratory Data Analysis (EDA)
- [x] **Task 3:** Data Visualization Dashboard
- [x] **Task 4:** Rating-Based Sentiment Analysis

## 🛠️ Technologies Used
- **Language:** Python
- **Libraries:** Pandas, NumPy, Matplotlib, Seaborn, BeautifulSoup, Requests

## 📊 Dataset
- **Source:** BooksToScrape
- **Total Records:** 1,000 Books
- **Features Captured:** Title, Price, Star Rating, Availability, URL

## 📁 Output Artifacts Generated
- `report/EDA_Report.txt` (Exploratory Data Analysis Report)
- `report/Books_Dashboard.png` (6-Panel Visual Executive Dashboard)
- `report/Sentiment_Report.txt` (Sentiment Analysis Summary Report)
- `report/Sentiment_Distribution.png` (Sentiment Breakdown Bar Chart)
- `report/books_with_sentiment.csv` (Enriched Dataset with Sentiment Tags)

## 🏃 How to Run the Project
1. Run Web Scraper:
   ```bash
   python scraper.py