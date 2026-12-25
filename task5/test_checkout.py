from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from test_login import login


def click(wait, element_id):
    wait.until(EC.element_to_be_clickable((By.ID, element_id))).click()


def check_error(driver, wait, message):
    click(wait, "continue")
    error = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
    assert message in error.text


def test_checkout(driver):
    wait = login(driver, "standard_user", "secret_sauce")
    wait.until(EC.url_contains("inventory.html"))

    # add two items
    click(wait, "add-to-cart-sauce-labs-backpack")
    click(wait, "add-to-cart-sauce-labs-bike-light")
    assert driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text == "2"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    wait.until(EC.url_contains("cart.html"))
    assert len(driver.find_elements(By.CLASS_NAME, "cart_item")) == 2

    click(wait, "checkout")
    wait.until(EC.url_contains("checkout-step-one.html"))

    # form validation messages
    check_error(driver, wait, "First Name is required")
    driver.find_element(By.ID, "first-name").send_keys("Test")
    check_error(driver, wait, "Last Name is required")
    driver.find_element(By.ID, "last-name").send_keys("Student")
    check_error(driver, wait, "Postal Code is required")
    driver.find_element(By.ID, "postal-code").send_keys("560001")

    click(wait, "continue")
    wait.until(EC.url_contains("checkout-step-two.html"))

    click(wait, "finish")
    wait.until(EC.url_contains("checkout-complete.html"))
    message = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "complete-header")))
    assert message.text == "Thank you for your order!"
    driver.save_screenshot("order_success.png")
