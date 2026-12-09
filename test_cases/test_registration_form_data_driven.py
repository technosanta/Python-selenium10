import logging
from pathlib import Path

import pytest

from pages.test_registration_form import RegistrationForm
from util.excel_reader import read_excel_parameters


TEST_DATA_FILE = Path(__file__).parents[1] / "testdata" / "Testdata.xlsx"
COLUMNS = [
    "FirstName",
    "Email",
    "Phone",
    "Gender",
    "DOB",
    "Subjects",
    "Hobbies",
    "Picture",
    "Address",
    "State",
    "City",
]
REGISTRATION_DATA = read_excel_parameters(
    TEST_DATA_FILE,
    sheet_name="Sheet1",
    columns=COLUMNS,
)


@pytest.mark.sanity
@pytest.mark.regression
@pytest.mark.parametrize(
    "first_name,email,phone,gender,dob,subjects,hobbies,picture,address,state,city",
    REGISTRATION_DATA,
)
def test_fill_and_submit_registration_form(
    driver,
    first_name,
    email,
    phone,
    gender,
    dob,
    subjects,
    hobbies,
    picture,
    address,
    state,
    city,
):
    registration_form = RegistrationForm(driver)

    logging.info("Filling complete registration form from Excel data")

    registration_form.fill_form(
        first_name=first_name,
        email=email,
        phone=str(phone),
        gender=gender,
        dob=str(dob) if dob is not None else None,
        subjects=subjects,
        hobbies=hobbies,
        picture=picture,
        address=address,
        state=state,
        city=city,
    )

    registration_form.validate_first_name(first_name)
    registration_form.validate_email(email)
    registration_form.validate_phone(str(phone))
    registration_form.click_login()

