import logging
from pathlib import Path

import pytest

from pages.test_registration_form import RegistrationForm
from util.excel_reader import read_excel_parameters


TEST_DATA_FILE = Path(__file__).parents[1] / "testdata" / "Testdata.xlsx"
REGISTRATION_DATA = read_excel_parameters(
    TEST_DATA_FILE,
    sheet_name="Sheet1",
    columns=["FirstName", "Email", "Phone"],
)

@pytest.mark.sanity
@pytest.mark.parametrize("first_name,email,phone", REGISTRATION_DATA)
@pytest.mark.regression
def test_fill_registration_form(driver, first_name, email, phone):

    # Create an instance of the RegistrationForm page object
    registration_form = RegistrationForm(driver)

    logging.info(f"Filling the registration form with First Name: {first_name}, Email: {email}, Phone: {phone}")
    # Fill the registration form
    registration_form.fill_form(first_name, email, str(phone))
