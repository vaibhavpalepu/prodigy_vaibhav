import json
import os

import pytest
from selenium import webdriver

# name : (browser options, BrowserStack settings)
TARGETS = {
    "chrome": (webdriver.ChromeOptions, {"os": "Windows", "osVersion": "11"}),
    "firefox": (webdriver.FirefoxOptions, {"os": "Windows", "osVersion": "11"}),
    "edge": (webdriver.EdgeOptions, {"os": "Windows", "osVersion": "11"}),
    "safari": (webdriver.SafariOptions, {"os": "OS X", "osVersion": "Sonoma"}),
    "android": (webdriver.ChromeOptions, {"deviceName": "Samsung Galaxy S23", "osVersion": "13"}),
    "iphone": (webdriver.SafariOptions, {"deviceName": "iPhone 15", "osVersion": "17"}),
}


def pytest_addoption(parser):
    parser.addoption("--target", default="local", choices=["local", *TARGETS])


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        item.passed = report.passed


@pytest.fixture
def driver(request):
    target = request.config.getoption("--target")

    if target == "local":
        options = webdriver.ChromeOptions()
        # stops Chrome's password popup from blocking the test
        options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_leak_detection": False,
        })
        browser = webdriver.Chrome(options=options)
    else:
        options_class, settings = TARGETS[target]
        options = options_class()
        options.set_capability("bstack:options", {
            **settings,
            "userName": os.environ["BROWSERSTACK_USERNAME"],
            "accessKey": os.environ["BROWSERSTACK_ACCESS_KEY"],
            "buildName": "Task 04",
            "sessionName": f"{target} - {request.node.name}",
        })
        browser = webdriver.Remote("https://hub-cloud.browserstack.com/wd/hub", options=options)

    yield browser

    if target != "local":
        status = "passed" if getattr(request.node, "passed", False) else "failed"
        command = {"action": "setSessionStatus", "arguments": {"status": status}}
        browser.execute_script("browserstack_executor: " + json.dumps(command))
    browser.quit()
