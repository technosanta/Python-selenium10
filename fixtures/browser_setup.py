import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


TARGET_URL = "https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"

@pytest.fixture()
def driver(request):
    # --- SETUP ---
    browser=None
    if request.config.getoption("--browser") == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--headed")
        options.add_argument("--start-maximized")
        service = Service(ChromeDriverManager().install())
        browser = webdriver.Chrome(service=service, options=options)
    elif request.config.getoption("--browser")== "firefox":
        # Add Firefox-specific setup here if needed
        browser = webdriver.Firefox()
    elif request.config.getoption("--browser") == "edge":
        # Add Edge-specific setup here if needed
        browser = webdriver.Edge()

    else:
        raise ValueError("Unsupported browser. Please use 'chrome', 'firefox', or 'edge'.")
    browser.implicitly_wait(10)
    browser.maximize_window()
    browser.get(TARGET_URL)

    yield browser  # Pass control to the test

    # --- TEARDOWN ---
    browser.quit()

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser to run tests on")
