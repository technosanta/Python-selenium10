import logging
import time

import pytest
import pytest_check as check
from selenium.common.exceptions import NoSuchElementException

from pages.browser_windows_page import BrowserWindowsPage


logger = logging.getLogger(__name__)


def test_browser_windows_pom_flow(driver, attach_screenshot):
    """Student-friendly POM test covering assertions, logs, and screenshots."""
    windows_page = BrowserWindowsPage(driver)

    # STEP 1: Open page and validate main elements.
    start_time = time.time()
    windows_page.load()
    elapsed_time = time.time() - start_time

    logger.info("Page loaded in %.2f seconds", elapsed_time)
    if elapsed_time > 5.0:
        logger.warning("Page load was slow: %.2fs", elapsed_time)

    attach_screenshot("01_Main_Browser_Windows_Page")

    assert elapsed_time < 15.0, f"Page took too long to load: {elapsed_time:.2f}s"
    actual_title = windows_page.get_title()
    assert "Selenium Practice - Browser Windows" in actual_title, f"Wrong title: '{actual_title}'"

    button_labels = windows_page.get_action_button_labels()
    assert len(button_labels) == 3, f"Expected 3 buttons, found {len(button_labels)}"
    assert button_labels == ["New Tab", "New Window", "New Window Message"], "Button names do not match"

    # Exception assertion.
    with pytest.raises(NoSuchElementException):
        windows_page.find_non_existent_element()
    logger.info("Verified NoSuchElementException was raised as expected.")

    # STEP 2: Click New Tab and switch browser window.
    original_handle = driver.current_window_handle
    logger.debug("Original tab ID: %s", original_handle)

    assert windows_page.is_new_tab_button_enabled() is True, "'New Tab' button should be enabled"
    windows_page.click_new_tab()
    new_handle = windows_page.switch_to_new_window(original_handle, expected_count=2)

    assert new_handle is not None, "Could not switch to the new tab"
    assert new_handle != original_handle, "New tab ID must be different from original tab ID"

    attach_screenshot("02_New_Tab_Opened")

    heading_text = windows_page.get_child_heading_text()
    check.equal(len(windows_page.get_window_handles()), 2, "Expected 2 open browser tabs")
    check.is_in("Selenium", heading_text, f"Expected 'Selenium' in heading, got '{heading_text}'")
    check.is_true(windows_page.is_child_heading_displayed(), "Heading in new tab should be visible")
    logger.info("Soft assertions inside New Tab completed.")

    # STEP 3: Close new tab and return to the main page.
    logger.info("Closing new tab and switching back to main window...")
    driver.close()
    driver.switch_to.window(original_handle)

    assert len(windows_page.get_window_handles()) == 1, "New tab was not closed"
    assert windows_page.get_current_url() == BrowserWindowsPage.URL, "Did not return to original URL"

    attach_screenshot("03_Returned_To_Original_Window")
    logger.info("Test finished successfully!")