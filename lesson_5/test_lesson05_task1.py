from selenium import webdriver
from selenium.webdriver.common.by import By


def test_navigation():
    driver = webdriver.Chrome()

    driver.get("https://httpbin.qa-territory.online")
    element = driver.find_element(By.CSS_SELECTOR, 'a[href="/forms/post"]')
    element.click()

    url = driver.current_url
    print("URL после клика:", url)

    driver.back()

    print("URL после возврата:", driver.current_url)

    driver.quit()
