from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
import json
import time

def amazon_product_data(alphabets) :
    print(f"Amazon received : {alphabets}")
    PyNAME = alphabets.replace(f"{alphabets}", f"{'_'.join(alphabets.split())}")

    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_experimental_option("detach", True)
    driver: WebDriver = webdriver.Chrome(options=chrome_options)

    driver.get("https://www.amazon.in/")

    all_products = []
    all_prices = []
    all_links = []

    last_height = driver.execute_script(
        "return document.body.scrollHeight"
    )

    time.sleep(3)
    search_bar = driver.find_element(By.ID, "twotabsearchtextbox")
    search_bar.send_keys(alphabets, Keys.ENTER)
    print(f"Accessed Web......")

    while True:
        driver.execute_script("window.scrollTo(0 , document.body.scrollHeight);")
        time.sleep(5)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height

    product_name = driver.find_elements(By.CLASS_NAME, "a-size-base-plus.a-spacing-none.a-color-base.a-text-normal")
    for products in product_name:
        p_names = f"Product: {products.text}"
        all_products.append(p_names)
    print("Scraping Product names .....")

    product_price = driver.find_elements(By.CLASS_NAME, "a-price-whole")

    time.sleep(3)
    print(f"Loading.........🔃")
    for price in product_price:
        amazon_price = f" Price : ₹{price.text}"
        all_prices.append(amazon_price)
    print("Product prices Scraped ....")

    time.sleep(3)
    print(f"Loading Links.........🔃")
    links = driver.find_elements(By.CLASS_NAME, "a-link-normal.s-line-clamp-3.s-link-style.a-text-normal")
    for link in links:
        all_links.append(link.get_attribute("href"))
    print("Appending links to json data")

    amzn_product_data = list(zip(all_products, all_prices))

    print(f"Number of products : {len(product_name)}")
    print(f"NO. of prices : {len(product_price)}")
    print(f"NO. of links : {len(links)}")

    print("Everything is done you can now exit browser 😎")

    try:
        with open(f"../sdata_files/{PyNAME}amzn.json", "w", encoding="utf-8") as file:
            json.dump(amzn_product_data, file, indent=4, ensure_ascii=False)

    except Exception as e:
        print(f"Error saving file: {e}")

    print(f"Scraped the data and ported to sdata_files directory you can quit now👍")

    time.sleep(3)
    driver.quit()


