import logging
import pytest

from fixtures.browser_setup import driver

logging.basicConfig(level=logging.INFO)
log = logging.getLogger(__name__)

@pytest.mark.sanity
def test_page_title(driver):
    log.info("Verifying the title of the page")
    assert "Selenium Practice" in driver.title or "Automation" in driver.title

@pytest.mark.sanity
@pytest.mark.regression
def test_page_url(driver):
    log.info("Verifying the current URL of the page")
    log.error("Intentional error for demonstration purposes")
    assert driver.current_url == "https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"
