# Task 03: Automated Login Test

**Website:** https://www.saucedemo.com  
**Tools:** Python, Selenium, pytest  
**Script:** test_login.py (uses conftest.py)


## Test cases

| No. | Username | Password | Expected | Result |
|---|---|---|---|---|
| 1 | standard_user | secret_sauce | Products page opens | |
| 2 | wrong_user | secret_sauce | Username and password do not match | |
| 3 | standard_user | wrong_password | Username and password do not match | |
| 4 | (empty) | secret_sauce | Username is required | |
| 5 | standard_user | (empty) | Password is required | |
| 6 | (empty) | (empty) | Username is required | |
| 7 | locked_out_user | secret_sauce | User is locked out | |

## Output

All 7 tests passed.

![Login test output](screenshots/login_output.png)

## Problems I faced

When I first ran the tests, PowerShell showed an error saying `pytest` was not recognized. I fixed this by running it through Python with `python -m pytest test_login.py -v` instead. After that, all the tests ran without any other problems.

## Conclusion

The login page works correctly. The valid login opened the products page, and the invalid logins (wrong username, wrong password, empty fields and a locked-out user) all showed the correct error messages. All 7 test cases passed.
