👟 Mochi Shoes Women's Sneakers Scraper
This Python script scrapes product names, prices, and discounts for women's sneakers listed on the Mochi Shoes website
. It loops through multiple pages and stores the scraped data into a structured CSV file.

📌 Features

Scrapes multiple pages (pages 1 to 4)

Extracts:
Product names
Prices (in INR)
Discounts (if available)
Saves data to Product_Details.csv
Stores each page’s HTML locally (e.g., page_1.html, page_2.html, etc.)

🛠️ Tech Stack

Python 3
requests
 – HTTP library

BeautifulSoup
 – HTML parsing

pandas
 – data manipulation

time – for polite scraping delays

⚙️ Setup & Installation
Clone this repository or copy the script.
Install required libraries using pip:
pip install requests beautifulsoup4 pandas


Run the script:

python script_name.py

💾 Output
✅ CSV File: Product_Details.csv
Product Name	      Product Price (INR)	  Discount
Casual White Shoes	1999	                20% OFF
Stylish Sneakers	  2599	                  N/A
...	...	...

📂 HTML Files (Optional for Debugging)

page_1.html
page_2.html


...
