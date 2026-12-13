from selenium import webdriver
from time import sleep


def test_session_storage_auth():
    driver = webdriver.Chrome()

    driver.get("https://gitflic.ru/")

    driver.add_cookie({
        "name": "SESSION",
        "value": "YzE4MmJkYjMtOWE5ZC00ZTJiLTk0ZDEtNWE0YTg0YWZmYzc0",
        "domain": "gitflic.ru"
    })
    sleep(5)

    driver.refresh()
    driver.get("https://gitflic.ru/project?sort=updated_at&direction=ASC")
    url_user1 = driver.current_url
    print("url пользователя 1:", url_user1)
    sleep(5)

    driver.delete_all_cookies()
    driver.get("https://gitflic.ru/")

    driver.add_cookie({
            "name": "SESSION",
            "value": "YjQ3MGE0ZjUtOGVjMS00NmVmLWEyYTEtNWVmMWY0NmNiZjVm",
            "domain": "gitflic.ru"
        })

    driver.refresh()
    driver.get("https://gitflic.ru/project?sort=updated_at&direction=ASC")
    url_user2 = driver.current_url
    print("url пользователя 2:", url_user2)
    sleep(5)

    driver.quit()
