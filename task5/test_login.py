import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://www.saucedemo.com/"


def login(driver, username, password):
    driver.get(URL)
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    return wait


# positive test case
def test_valid_login(driver):
    wait = login(driver, "standard_user", "secret_sauce")
    wait.until(EC.url_contains("inventory.html"))


# negative test cases
@pytest.mark.parametrize("username, password, message", [
    ("wrong_user", "secret_sauce", "Username and password do not match"),
    ("standard_user", "wrong_password", "Username and password do not match"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
    ("", "", "Username is required"),
    ("locked_out_user", "secret_sauce", "locked out"),
])
def test_invalid_login(driver, username, password, message):
    wait = login(driver, username, password)
    error = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
    assert message in error.text
    assert "inventory.html" not in driver.current_url
