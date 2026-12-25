# Task 05: Automated Checkout Test

**Website:** https://www.saucedemo.com  
**Tools:** Python, Selenium, pytest  
**Script:** test_checkout.py (uses conftest.py and the login function in test_login.py)


## What the script checks

| Step | Check | Result |
|---|---|---|
| Login | Products page opens | Pass |
| Add two items | Cart badge shows 2 | Pass |
| Open cart | Cart page has 2 items | Pass |
| Checkout with empty form | First name error is shown | Pass |
| First name only | Last name error is shown | Pass |
| No postal code | Postal code error is shown | Pass |
| Fill all fields | Overview page opens | Pass |
| Finish | "Thank you for your order!" is shown | Pass |

## Output

The test passed in 17.67 seconds.

![Checkout test output](screenshots/checkout_output.png)

Success page after the order:

![Order success](screenshots/order_success.png)

## Problems I faced

I did not face any problems while running this test. It passed on the first run. The script waits for each page to load before clicking, so it did not fail because of timing.

## Conclusion

The checkout flow on saucedemo.com works correctly. Items were added to the cart, the form showed the right error message for each missing field, and the order finished with the message "Thank you for your order!".
