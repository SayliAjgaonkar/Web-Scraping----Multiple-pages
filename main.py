import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

product_names = []
product_prices = []
discounts = []


for i in range (1,5):
    url = "https://www.mochishoes.com/women-sneakers?page=(i)"
    r = requests.get(url)

    with open (f"page_{i}.html","w", encoding='utf-8') as f:
        f.write(r.text)

    htmlcontent = r.content

    soup = BeautifulSoup(htmlcontent, 'html.parser')

    products_divs = soup.find_all("div", class_="col-sm-6 col-xs-6 col-6 new-class col-md-4 banner removep")


    # print(products_divs)


    for div in products_divs:
        name = div.find("p", class_="name")
        product_name = name.get_text(strip=True)if name else "N/A"
        product_names.append(product_name)
    
    # print(product_names)    
    # print(len(product_names))

    

    for div in products_divs:
        price_span = div.find("span", class_="price font-bold")
    
        if price_span:
            price_text = price_span.get_text(strip=True).replace("₹", "").strip() if price_span else "N/A"
            product_prices.append(price_text)

    # print(product_prices)
    # print(len(product_prices))
    
    

    for div in products_divs:
        disc = div.find('span',class_="discount-number")
        discount = disc.get_text(strip=True) if disc else "N/A"
        discounts.append(discount)
    
    # print(discounts)
    # print(len(discounts))
    
    # print(product_names,product_prices,discounts)

df = pd.DataFrame({
    "Product Name": product_names,
    "Product Price (INR)": product_prices,
    "Discount": discounts
        })

df.to_csv("Product_Details.csv", index=False)
print(df)

time.sleep(2) 