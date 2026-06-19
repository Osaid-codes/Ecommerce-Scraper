from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
import json
import time


def flipkart_products_data(alphabets) :
    print(f"flipkart received : {alphabets}")
    PyNAME = alphabets.replace(f"{alphabets}", f"{'_'.join(alphabets.split())}")

    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_experimental_option("detach", True)
    driver: WebDriver = webdriver.Chrome(options=chrome_options)

    driver.get("https://www.flipkart.com/")

    all_prices = []
    all_products = []
    all_links = []

    close_login_page = WebDriverWait(driver,10).until(
        EC.presence_of_element_located(
            (By.XPATH , "/html/body/div[5]/div/span"))
        )
    close_login_page.click()
    print(f"Access the login page")

    search_btn = driver.find_element(By.CLASS_NAME , "nw1UBF.v1zwn25")
    search_btn.send_keys(alphabets, Keys.ENTER)

    time.sleep(5)
    product_name = driver.find_elements(By.CLASS_NAME , "pIpigb")
    for product in product_name :
        prd = f" Product : {product.text}"
        all_products.append(prd)
    print(f"No. of products scraped  {len(product_name)}")

    product_price = driver.find_elements(By.CSS_SELECTOR , ".QiMO5r .hZ3P6w")
    for price in product_price :
        prc = f" Price : {price.text}"
        all_prices.append(prc)
    print(f"No. of prices scraped : {len(product_price)}")

    products_link = driver.find_elements(By.CLASS_NAME , "fb4uj3")
    for link in products_link :
        lin = link.get_attribute("href")
        all_links.append(lin)
    print(f"No. of links scraped : {len(products_link)}")

    data = list(zip(all_products,all_prices))

    try :
        with open(f"../sdata_files/{PyNAME}fpkt.json" , "w" , encoding="utf-8") as file :
            json.dump(data,file,indent=4,ensure_ascii=False)
    except Exception as e :
        print(f"Error saving file : {e}")

    print(f"Everything is scraped now you can quit ")
    print(f"All data of flipkart is scraped,data file is ported to sdata_files directory")

    time.sleep(2)
    driver.quit()


