import requests
from bs4 import BeautifulSoup
import csv
import time

def scrape_all_books():
    # We will scrape 50 pages (Total books approx 1000)
    total_pages = 50
    
    # Create the CSV file and write the header ONLY ONCE
    filename = "all_books_data.csv"
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Book Title", "Price", "Availability", "Rating"])

        print("--- Starting the scraper for 50 pages...")

        # Loop through pages 1 to 50
        for page in range(1, total_pages + 1):
            
            # Construct the URL dynamically for each page
            url = f"http://books.toscrape.com/catalogue/page-{page}.html"
            
            try:
                # Send request
                response = requests.get(url)
                
                if response.status_code == 200:
                    soup = BeautifulSoup(response.text, "html.parser")
                    
                    # Find all books on the current page
                    books = soup.find_all("article", class_="product_pod")
                    
                    for book in books:
                        # 1. Title
                        title = book.h3.find("a")["title"]
                        
                        # 2. Price
                        price = book.find("p", class_="price_color").text
                        
                        # 3. Availability
                        availability = book.find("p", class_="instock availability").text.strip()
                        
                        # 4. Rating (Example: "Three") -> We extract the second class name
                        # The class looks like: "star-rating Three"
                        rating_class = book.find("p", class_="star-rating")["class"]
                        rating = rating_class[1] if len(rating_class) > 1 else "Unknown"

                        # Write row to CSV
                        writer.writerow([title, price, availability, rating])
                    
                    print(f" Page {page}/{total_pages} scraped successfully ({len(books)} books).")
                    
                else:
                    print(f" Failed to retrieve page {page}")

            except Exception as e:
                print(f"!!Error on page {page}: {e}")
            
            #Wait 1 second before requesting the next page to avoid blocking
            time.sleep(1)

    print(f"\n Mission Complete! All data saved to '{filename}'.")

if __name__ == "__main__":
    scrape_all_books()