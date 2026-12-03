# Task 3
import pandas as pd
import json
# import csv

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException


driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
driver.get("https://books.toscrape.com/")

# Trying to get the data from the website
# try:
#     driver.get("https://books.toscrape.com/")
# except Exception as e:
#     print("couldn't get the web page")
#     print(f"Exception: {type(e).__name__} {e}")
# finally:
#     driver.quit()


results = []
try:
    products = driver.find_elements(By.CSS_SELECTOR,'article.product_pod')
    # print(len(products))

    if not products:
        print("Products not found!")
    for product in products:
        title = product.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        # print(title)
        price = product.find_element(By.CSS_SELECTOR, "p.price_color").text
        # print(price)
        star_rating = product.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class")
        # print(type(star_rating))
        rating = star_rating.split(" ")[-1]
        # print(rating)
    
        results.append({'Title': title, 'Price': price, 'Rating': rating})    

except NoSuchElementException: # find_element() raises this exception if nothing matches
    print("The  section was not found.")

# print('results_count: ', len(results))
# print(results)

products_df = pd.DataFrame(results)
print(products_df)

# Task 4
# Writing to CSV
products_df.to_csv('assignment8/get_books.csv', index=False)

# Writing to JSON
with open('assignment8/get_books.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, indent=2, ensure_ascii=False)


driver.quit()









"""
<article class="product_pod">

<p class="star-rating Three">
                    <i class="icon-star"></i>
                    <i class="icon-star"></i>
                    <i class="icon-star"></i>
                    <i class="icon-star"></i>
                    <i class="icon-star"></i>
                
</p>

<div class=“product_price>
	<p class="price_color”>$51.77</p>
<div>

<h3>
<a href="catalogue/tipping-the-velvet_999/index.html" title="Tipping the Velvet">Tipping the Velvet</a>
</h3>
"""