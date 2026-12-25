# Task 04: Cross-Browser Testing with BrowserStack

**Website:** https://www.saucedemo.com (login page)  
**Tools:** Python, Selenium, pytest, BrowserStack Automate

## How to run

Set your BrowserStack username and access key (Windows PowerShell):

    $env:BROWSERSTACK_USERNAME="your_username"
    $env:BROWSERSTACK_ACCESS_KEY="your_key"

Then run one target at a time:

    pytest test_login.py --target=chrome -v
    pytest test_login.py --target=firefox -v
    pytest test_login.py --target=safari -v
    pytest test_login.py --target=edge -v
    


## Results

| Target | Tests passed (out of 7) | Time per test | Issues or differences |
|---|---|---|---|
| Chrome 159, Windows 11 | 7 | 5 to 8 seconds | None |
| Firefox, Windows 11 | 7 | 11 to 13 seconds | Slower than the other browsers |
| Edge, Windows 11 | 7 | 6 to 7 seconds | First test took 1 minute 3 seconds |
| Safari, macOS Sonoma | 7 | 5 to 7 seconds | None |

## Issues and differences found

- All 7 login tests passed on Chrome, Firefox, Edge and Safari. The error messages and the page behaviour were the same in every browser, so no functional problems were found.
- Firefox took 11 to 13 seconds per test, which is about twice as long as Chrome (5 to 8 seconds).
- On Edge, the first test took 1 minute 3 seconds, but the other six took only 6 to 7 seconds. This is probably the time BrowserStack took to start the Edge browser, not a problem with the website.
- These are speed differences only. They are most likely caused by the test environment and not by the web page.

## Screenshots

### Chrome
![Chrome results on BrowserStack](screenshots/chrome_browserstack.png)

### Firefox
![Firefox results on BrowserStack](screenshots/firefox_browserstack.png)

### Edge
![Edge results on BrowserStack](screenshots/edge_browserstack.png)

### Safari
![Safari results on BrowserStack](screenshots/safari_browserstack.png)

## Conclusion

The login page of saucedemo.com works the same way on Chrome, Firefox, Edge and Safari. All 7 test cases passed on all four browsers, so there are no compatibility problems with the login function. The only difference I noticed was speed: Firefox was slower, and the first Edge test took longer to start. I think this was because of the cloud testing environment. I learned how to run the same Selenium tests on different browsers using BrowserStack.


