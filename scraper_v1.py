import requests
from bs4 import BeautifulSoup
import csv

# 1. Define the target URL
url = "http://books.toscrape.com/"

# 2. Send a GET request to the website
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

try:
    response = requests.get(url, headers=headers)
    
    # Check if the request was successful (Status Code 200)
    if response.status_code == 200:
        print("Successfully connected to the website!")

        # 3. Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, "html.parser")

        # 4. Create (or open) a CSV file to write data
        
        with open("books_data.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            
            # Write the header row
            writer.writerow(["Book Title", "Price", "Availability"])

            # 5. Find all book containers (HTML elements)
        
            books = soup.find_all("article", class_="product_pod")

            # Loop through each book container to extract details
            for book in books:
                # Extract the full title (it's inside the 'title' attribute of the <a> tag)
                title = book.h3.find("a")["title"]
                
                # Extract the price (inside a <p> tag with class "price_color")
                price = book.find("p", class_="price_color").text
                
                # Extract availability (inside <p> with class "instock availability")
                # .strip() removes extra whitespace/newlines
                availability = book.find("p", class_="instock availability").text.strip()

                # Write the extracted data as a row in the CSV file
                writer.writerow([title, price, availability])

            print(f"Scraping completed! Saved {len(books)} books to 'books_data.csv'.")

    else:
        print(f"Failed to retrieve the page. Status code: {response.status_code}")

except Exception as e:
    print(f"An error occurred: {e}")