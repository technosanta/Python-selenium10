import base64
from datetime import datetime
from pathlib import Path

import pytest
import allure
from selenium import webdriver
from pytest_html import extras as html_extras


PROJECT_ROOT = Path(__file__).resolve().parent
SCREENSHOT_DIR = PROJECT_ROOT / "reports" / "screenshots"
TARGET_URL = "https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    function = getattr(item, "function", None)
    report.description = str(function.__doc__).strip() if function and function.__doc__ else ""

    # Attach screenshots for failed setup, call, or teardown phases.
    if report.failed:
        driver = getattr(item, "funcargs", {}).get("driver")
        if driver:
            SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            safe_name = "_".join(item.nodeid.replace("::", "_").replace("/", "_").split())
            screenshot_path = SCREENSHOT_DIR / f"{safe_name}_{timestamp}.png"

            try:
                driver.save_screenshot(str(screenshot_path))
                screenshot_bytes = screenshot_path.read_bytes()
                allure.attach(screenshot_bytes, name="Failure Screenshot", attachment_type=allure.attachment_type.PNG)
                encoded_image = base64.b64encode(screenshot_bytes).decode("utf-8")
                report.extras = getattr(report, "extras", []) + [
                    html_extras.image(encoded_image, name="Failure Screenshot")
                ]
            except Exception as error:
                report.extras = getattr(report, "extras", []) + [
                    html_extras.text(
                        f"Screenshot could not be captured: {error}",
                        name="Screenshot Error",
                    )
                ]


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser to run tests on")


@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser").lower()

    if browser_name == "chrome":
        browser = webdriver.Chrome()
    elif browser_name == "firefox":
        browser = webdriver.Firefox()
    elif browser_name == "edge":
        browser = webdriver.Edge()
    else:
        raise pytest.UsageError(f"Unsupported browser: {browser_name}")

    browser.implicitly_wait(10)
    browser.maximize_window()
    browser.get(TARGET_URL)

    yield browser
    browser.quit()


@pytest.fixture
def attach_screenshot(driver, extras):
    """Save a screenshot and attach it to the pytest HTML report."""

    def _attach(name):
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        safe_name = "".join(character if character.isalnum() or character in "-_" else "_" for character in name)
        screenshot_path = SCREENSHOT_DIR / f"{safe_name}_{timestamp}.png"

        driver.save_screenshot(str(screenshot_path))
        screenshot_bytes = screenshot_path.read_bytes()
        allure.attach(screenshot_bytes, name=name, attachment_type=allure.attachment_type.PNG)
        encoded_image = base64.b64encode(screenshot_bytes).decode("utf-8")
        extras.append(html_extras.image(encoded_image, name=name))

    return _attach


