from selenium.webdriver.common.by import By
from pages.basepage import BasePage
class BrowserWindowsPage(BasePage):
    """Page Object representing the Tutorialspoint Browser Windows page."""
    URL = "https://www.tutorialspoint.com/selenium/practice/browser-windows.php"
    # 1. PAGE LOCATORS (Stored centrally at the top of the class)
    ALL_ACTION_BUTTONS = (By.XPATH, "//main//button[contains(@class, 'btn-primary')]")
    NEW_TAB_BUTTON = (By.XPATH, "//button[text()='New Tab']")
    NEW_WINDOW_BUTTON = (By.XPATH, "//button[text()='New Window']")
    NEW_WINDOW_MSG_BUTTON = (By.XPATH, "//button[text()='New Window Message']")
    CHILD_PAGE_HEADING = (By.TAG_NAME, "h1")
    INVALID_GHOST_ELEMENT = (By.ID, "invalid-ghost-element")
    def __init__(self, driver):
        # Pass 'driver' up to BasePage so we can use self.click(),
        # self.get_text(), self.is_displayed()
        super().__init__(driver)
        # 2. PAGE ACTIONS (Readable methods used by test cases)
    def load(self):
        """Open the Browser Windows practice page."""
        self.open_url(self.URL)
    def get_action_button_labels(self):
        """Return a list of labels for all action buttons on the page."""
        buttons = self.find_all(self.ALL_ACTION_BUTTONS)
        labels = [btn.text.strip() for btn in buttons]
        self.logger.info(f"Found action buttons: {labels}")
        return labels
    def is_new_tab_button_enabled(self):
        """Check if the 'New Tab' button is clickable/enabled."""
        return self.find(self.NEW_TAB_BUTTON).is_enabled()
    def click_new_tab(self):
        """Click the 'New Tab' button."""
        self.click(self.NEW_TAB_BUTTON)
    def get_child_heading_text(self):
        """Read the H1 text inside the newly opened tab."""
        return self.get_text(self.CHILD_PAGE_HEADING)
    def is_child_heading_displayed(self):
        """Return True if the H1 heading is visible in the new tab."""
        return self.is_displayed(self.CHILD_PAGE_HEADING)
    def find_non_existent_element(self):
        """Try finding a missing element (used to test exception handling)."""
        self.logger.info("Searching for an element that does not exist...")
        return self.driver.find_element(*self.INVALID_GHOST_ELEMENT)