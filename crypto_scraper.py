from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time
from datetime import datetime
import os

def fetch_crypto_data():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # Run without showing browser
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    driver.get("https://coinmarketcap.com/")
    time.sleep(5)  # wait for the page to fully load

    coins = []
    rows = driver.find_elements(By.XPATH, '//tbody/tr')[:10]  # Top 10 coins

    for row in rows:
        name = row.find_element(By.XPATH, './td[3]//p').text
        price = row.find_element(By.XPATH, './td[4]//span').text
        change_24h = row.find_element(By.XPATH, './td[5]//span').text
        market_cap = row.find_element(By.XPATH, './td[8]//span').text

        coins.append({
            'Name': name,
            'Price': price,
            '24h Change': change_24h,
            'Market Cap': market_cap,
            'Timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    driver.quit()

    df = pd.DataFrame(coins)
    file_exists = os.path.isfile('data.csv')
    df.to_csv('data.csv', mode='a', index=False, header=not file_exists)
    print("✅ Data saved to data.csv")
