from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_dynamic_loading():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 20)
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")

    start_btn = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#start button"))
        )
    start_btn.click()

    wait.until(EC.visibility_of_element_located
               ((By.XPATH, "//h4[text()='Hello World!']"))
               )
    text_element = driver.find_element(By.XPATH, "//h4[text()='Hello World!']")

    import os

    if not os.path.exists("screenshots"):
        os.makedirs("screenshots")

    driver.save_screenshot(("screenshots/full_screen.png"))

    if not driver.save_screenshot("screenshots/full_screen.png"):
        print("Failed to save screenshot")

    assert text_element.text == "Hello World!"
    "Сообщение 'Hello World!'не появилось"

    driver.quit()
