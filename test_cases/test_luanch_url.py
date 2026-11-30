import logging

import pytest

from fixtures.browser_setup import driver

@pytest.mark.sanity
def test_page_title(driver):
    logging.info(logging.INFO, "Verifying the title of the page")
    assert "Selenium Practice1" in driver.title or "Automation" in driver.title

@pytest.mark.sanity
@pytest.mark.regression
def test_page_url(driver):
    logging.info(logging.INFO, "Verifying the current URL of the page")
    assert driver.current_url == "https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"
