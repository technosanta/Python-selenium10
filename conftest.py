import os
import base64
from datetime import datetime

import pytest
from selenium import webdriver
from pytest_html import extras as html_extras


SCREENSHOT_DIR = os.path.join(os.getcwd(), "reports", "screenshots")
TARGET_URL = "https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"


def pytest_html_report_title(report):
    report.title = "Selenium Automation Test Suite Execution Report"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    report.description = str(item.function.__doc__) if hasattr(item, "function") else ""

    # Attach screenshots only for failed test cases.
    if report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs(SCREENSHOT_DIR, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            safe_name = "_".join(item.nodeid.replace("::", "_").replace("/", "_").split())
            screenshot_path = os.path.join(SCREENSHOT_DIR, f"{safe_name}_{timestamp}.png")

            try:
                driver.save_screenshot(screenshot_path)
                with open(screenshot_path, "rb") as screenshot:
                    encoded_image = base64.b64encode(screenshot.read()).decode("utf-8")
                report.extras = getattr(report, "extras", []) + [
                    html_extras.image(encoded_image, name="Failure Screenshot")
                ]
            except Exception as error:
                report.extras = getattr(report, "extras", []) + [html_extras.text(
                    f"Screenshot could not be captured: {error}", name="Screenshot error"
                )]


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser to run tests on")


@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser")
    if browser_name == "chrome":
        browser = webdriver.Chrome()
    elif browser_name == "firefox":
        browser = webdriver.Firefox()
    else:
        raise pytest.UsageError(f"Unsupported browser: {browser_name}")

    browser.implicitly_wait(10)
    browser.maximize_window()
    browser.get(TARGET_URL)

    yield browser
    browser.quit()


@pytest.fixture
def attach_screenshot(driver, extras):
    """Save a screenshot and attach it to the pytest-html report."""
    def _attach(name):
        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        safe_name = "".join(character if character.isalnum() or character in "-_" else "_" for character in name)
        screenshot_path = os.path.join(SCREENSHOT_DIR, f"{safe_name}_{timestamp}.png")

        driver.save_screenshot(screenshot_path)
        with open(screenshot_path, "rb") as screenshot:
            encoded_image = base64.b64encode(screenshot.read()).decode("utf-8")
        extras.append(html_extras.image(encoded_image, name=name))

    return _attach

