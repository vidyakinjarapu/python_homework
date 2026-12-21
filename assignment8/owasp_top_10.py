import time
import csv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
 # this much you've seen before

links = []
try:
    driver.get("https://owasp.org/www-project-top-ten/") 


    top10_link = driver.find_element(By.XPATH, "//a[normalize-space()='OWASP Top 10 2025']")
    time.sleep(2)                                  # pause before loading the next page
    driver.get(top10_link.get_attribute("href")) 

    heading = driver.find_element(By.XPATH, "//h3[contains(., 'Top 10:2025 List')]")
    # print(heading)

    top10_list = heading.find_element(By.XPATH, "following-sibling::ol[1]")

    ordered_li = top10_list.find_elements(By.TAG_NAME, "a")
    # print(len(ordered_li))

    for link in ordered_li:
        name = link.text.strip()
        url = link.get_attribute("href")
        if name and url:
            links.append({"Title": name, "Link": url})


except NoSuchElementException: # find_element() raises this exception if nothing matches
    print("The See also section was not found.")


driver.quit()

# print(len(links))
for link in links: print(link)

fieldnames = ["Title", "Link"]

with open("assignment8/owasp_top_10.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()      # Writes the "Title,Link" header row
    writer.writerows(links)   # Writes all dictionary values as rows