from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.basepage import BasePage


class RegistrationForm(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.first_name_field = (By.ID, "name")
        self.email_field = (By.ID, "email")
        self.mobile_field = (By.ID, "mobile")
        self.dob_field = (By.ID, "dob")
        self.subjects_field = (By.ID, "subjects")
        self.picture_field = (By.ID, "picture")
        self.address_field = (By.CSS_SELECTOR, "textarea[name='picture']")
        self.state_field = (By.ID, "state")
        self.city_field = (By.ID, "city")
        self.login_button = (By.CSS_SELECTOR, "input[type='submit'][value='Login']")

    def _enter_text(self, locator, value):
        if value is not None:
            element = self.find(locator)
            element.clear()
            element.send_keys(str(value))

    def _select_option(self, locator, value):
        if value:
            Select(self.find(locator)).select_by_visible_text(str(value))

    def _select_radio(self, field_name, option):
        if option:
            locator = (
                By.XPATH,
                f"//label[normalize-space()='{option}']/preceding-sibling::input[@type='radio']"
                if field_name == "Gender"
                else f"//label[normalize-space()='{option}']/preceding-sibling::input[@type='radio']",
            )
            self.click(locator)

    def _select_hobbies(self, hobbies):
        if not hobbies:
            return
        for hobby in [item.strip() for item in str(hobbies).split(",")]:
            if hobby:
                locator = (
                    By.XPATH,
                    f"//label[normalize-space()='{hobby}']/preceding-sibling::input[@type='checkbox']",
                )
                self.click(locator)

    def fill_form(self, first_name, email, phone, gender=None, dob=None,
                  subjects=None, hobbies=None, picture=None, address=None,
                  state=None, city=None):
        self._enter_text(self.first_name_field, first_name)
        self._enter_text(self.email_field, email)

        if gender:
            gender_locator = (
                By.XPATH,
                f"//label[normalize-space()='{gender}']/preceding-sibling::input[@type='radio']",
            )
            self.click(gender_locator)

        self._enter_text(self.mobile_field, phone)
        self._enter_text(self.dob_field, dob)
        self._enter_text(self.subjects_field, subjects)
        self._select_hobbies(hobbies)

        if picture:
            self.find(self.picture_field).send_keys(str(picture))

        self._enter_text(self.address_field, address)
        self._select_option(self.state_field, state)
        self._select_option(self.city_field, city)

    def click_login(self):
        self.click(self.login_button)

    def validate_first_name(self, expected_first_name):
        actual = self.find(self.first_name_field).get_attribute("value")
        assert actual == expected_first_name

    def validate_email(self, expected_email):
        actual = self.find(self.email_field).get_attribute("value")
        assert actual == expected_email

    def validate_phone(self, expected_phone):
        actual = self.find(self.mobile_field).get_attribute("value")
        assert str(actual) == str(expected_phone)
