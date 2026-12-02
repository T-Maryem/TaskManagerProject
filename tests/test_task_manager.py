from selenium import webdriver
from selenium.webdriver.common.by import By

def test_valid_login():

    driver = webdriver.Chrome()

    driver.get("http://127.0.0.1:5000")

    driver.find_element(
        By.ID,
        "username"
    ).send_keys("admin")

    driver.find_element(
        By.ID,
        "password"
    ).send_keys("admin123")

    driver.find_element(
        By.ID,
        "loginBtn"
    ).click()

    title = driver.find_element(
        By.ID,
        "dashboardTitle"
    ).text

    assert title == "Task Dashboard"

    driver.quit()
    
def test_add_task():

    driver = webdriver.Chrome()

    driver.get("http://127.0.0.1:5000")

    driver.find_element(
        By.ID,
        "username"
    ).send_keys("admin")

    driver.find_element(
        By.ID,
        "password"
    ).send_keys("admin123")

    driver.find_element(
        By.ID,
        "loginBtn"
    ).click()

    driver.find_element(
        By.ID,
        "taskInput"
    ).send_keys("Learn Selenium")

    driver.find_element(
        By.ID,
        "addTaskBtn"
    ).click()

    assert "Learn Selenium" in driver.page_source

    driver.quit()
    
def test_invalid_login():

    driver = webdriver.Chrome()

    driver.get("http://127.0.0.1:5000")

    driver.find_element(
        By.ID,
        "username"
    ).send_keys("wrong")

    driver.find_element(
        By.ID,
        "password"
    ).send_keys("wrong")

    driver.find_element(
        By.ID,
        "loginBtn"
    ).click()

    assert "Invalid Login" in driver.page_source

    driver.quit()