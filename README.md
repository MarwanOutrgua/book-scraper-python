# 📚 Books to Scrape - Full Catalogue Scraper

A robust Python web scraper designed to extract data from the entire [Books to Scrape](http://books.toscrape.com) bookstore. 

Unlike simple scrapers, this bot iterates through **all 50 pages** of the website to collect details for **1,000 books** automatically.

## 🚀 Key Features
- **Pagination Handling**: Automatically loops through pages 1 to 50.
- **Polite Scraping**: Implements `time.sleep` to respect the server and avoid getting blocked.
- **Data Extraction**: Captures Title, Price, Availability, and **Star Rating**.
- **Data Persistence**: Appends data dynamically to a CSV file (`all_books_data.csv`).

## 🛠️ Technologies Used
- **Python 3.x**
- **BeautifulSoup4** (HTML Parsing)
- **Requests** (HTTP Requests)
- **CSV** (Data Storage)

## 📦 How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/MarwanOutrgua/book-scraper-python.git](https://github.com/MarwanOutrgua/book-scraper-python.git)


1-Navigate to the project directory:
Bash:
cd book-scraper-python
______________________________

2-Install dependencies:
Bash:
pip install -r requirements.txt
______________________________

3-Run the scraper:
Bash:
python scraper_v1.py
Check the output file all_books_data.csv for the results!

📊 Output Example :
The generated CSV file contains the following columns: | Book Title | Price | Availability | Rating | |------------|-------|--------------|--------| | A Light in... | £51.77 | In stock | Three | | ... | ... | ... | ... |

Created by Marwan Outrgua