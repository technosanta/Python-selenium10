import logging

from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    """Parent class containing reusable Selenium methods and logging for all
    pages."""
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
    # Automatically names the logger after the child class (e.g., 'BrowserWindowsPage')
        self.logger = logging.getLogger(self.__class__.__name__)
    def open_url(self, url):
        self.logger.info(f"Opening URL: {url}")
        self.driver.get(url)
    def find(self, locator):
        self.logger.debug(f"Waiting for element presence: {locator}")
        return self.wait.until(EC.presence_of_element_located(locator))
    def find_all(self, locator):
        self.logger.debug(f"Finding all elements matching: {locator}")
        return self.driver.find_elements(*locator)
    def click(self, locator):
        try:
            self.logger.info(f"Clicking element: {locator}")
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except TimeoutException:
            self.logger.exception(f"Failed to click element (timed out): {locator}")
            raise
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        text = element.text.strip()
        self.logger.info(f"Read text '{text}' from {locator}")
        return text
    def is_displayed(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.is_displayed()
    def get_title(self):
        return self.driver.title
    def get_current_url(self):
        return self.driver.current_url
    def get_window_handles(self):
        return self.driver.window_handles
    def switch_to_new_window(self, original_handle, expected_count=2):
        self.wait.until(EC.number_of_windows_to_be(expected_count))
        for handle in self.driver.window_handles:
            if handle != original_handle:
                self.logger.info(f"Switched focus to new window handle: {handle}")
                self.driver.switch_to.window(handle)
                return handle
        return None