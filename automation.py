"""
Selenium automation example.
- Opens Google, searches for a term, and prints result titles.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import sys
import argparse


def run_search_example(query='Selenium Python'):
    # Make sure ChromeDriver is installed and in PATH or same folder
    try:
        driver = webdriver.Chrome()
    except Exception as e:
        print('Error launching browser. Make sure chromedriver is installed and in PATH.', e)
        sys.exit(1)

    driver.get('https://www.google.com')

    # Accept cookies / handle consent if shown
    try:
        consent = WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Accept')]"))
        )
        consent.click()
    except:
        pass  # No consent popup

    # Find search box, type query, hit Enter
    search = driver.find_element(By.NAME, 'q')
    search.send_keys(query + Keys.RETURN)

    # Wait until search results load
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, 'h3'))
        )
    except:
        print("No search results found.")
        driver.quit()
        return

    # Collect results
    results = driver.find_elements(By.CSS_SELECTOR, 'h3')
    print(f'Found {len(results)} results (showing titles):')
    for i, r in enumerate(results[:5], 1):
        print(f'{i}. {r.text}')

    time.sleep(2)
    driver.quit()


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--query', default='Selenium Python')
    args = p.parse_args()
    run_search_example(args.query)
