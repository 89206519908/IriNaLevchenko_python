from selenium import webdriver
from selenium.webdriver.common.by import By


def test_form_submission():
    driver = webdriver.Chrome()
    driver.get("https://httpbin.qa-territory.online/forms/post")

    name = driver.find_element(By.ID, "custname")
    name.send_keys("Ирина Левченко")

    button = driver.find_element(By.XPATH, "//button[text()='Submit']")
    button.click()

    url = driver.current_url
    print("URL после клика:", url)

    driver.quit()
