from selenium import webdriver
from bs4 import BeautifulSoup
import time

driver = webdriver.Chrome()
driver.get("https://www.olx.in/items/q-car-cover")

time.sleep(5)

soup = BeautifulSoup(driver.page_source, "html.parser")

items = soup.find_all("span", {"data-aut-id": "itemTitle"})

results = []

for item in items:
    text = item.get_text(strip = True)
    results.append(text)

with open("results.txt", "w", encoding="utf-8") as f:
    for line in results:
        f.write(line + "\n")

driver.quit()