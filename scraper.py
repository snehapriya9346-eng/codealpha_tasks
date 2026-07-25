import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "http://books.toscrape.com/catalogue/page-{}.html"
OUTPUT_FILE = "books_dataset.csv"

RATING_MAP = {
    "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
}

def scrape_page(page_num):
    url = BASE_URL.format(page_num)
    response = requests.get(url)
    if response.status_code != 200:
        return None  # no more pages

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    data = []
    for book in books:
        title = book.h3.a["title"]

        price_text = book.find("p", class_="price_color").text
        price = price_text.replace("£", "").strip()

        availability = book.find("p", class_="instock availability").text.strip()

        rating_class = book.find("p", class_="star-rating")["class"]
        rating_word = [c for c in rating_class if c != "star-rating"][0]
        rating = RATING_MAP.get(rating_word, 0)

        relative_link = book.h3.a["href"]
        book_url = "http://books.toscrape.com/catalogue/" + relative_link

        data.append({
            "title": title,
            "price_gbp": price,
            "availability": availability,
            "rating": rating,
            "url": book_url
        })

    return data


def scrape_all_books(max_pages=50):
    all_books = []
    for page in range(1, max_pages + 1):
        print(f"Scraping page {page}...")
        page_data = scrape_page(page)
        if page_data is None:
            print("No more pages found. Stopping.")
            break
        all_books.extend(page_data)
        time.sleep(0.5)  # be polite to the server
    return all_books


def save_to_csv(books, filename):
    if not books:
        print("No data to save.")
        return
    keys = books[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(books)
    print(f"Saved {len(books)} books to {filename}")


if __name__ == "__main__":
    all_books = scrape_all_books()
    save_to_csv(all_books, OUTPUT_FILE)