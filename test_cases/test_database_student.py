import logging

from util import DatabaseConnection


STUDENT = {
    "email": "selenium.student@example.com",
    "first_name": "Selenium",
    "last_name": "Pytest",
}


def test_student_record_has_id_email_first_and_last_name():
    """Insert a sample student if needed, then verify all requested columns."""
    with DatabaseConnection(database="tutorial_management_system") as db:
        student = db.fetch_one(
            "SELECT id, email, first_name, last_name FROM students WHERE email = %s",
            (STUDENT["email"],),
        )

        student_query = db.delete_value("DELETE FROM students WHERE email = %s", (STUDENT["email"],))
        logging.info(f"Deleted student record: {student_query}")
        if student is None:
            db.execute(
                "INSERT INTO students (email, first_name, last_name) VALUES (%s, %s, %s)",
                (STUDENT["email"], STUDENT["first_name"], STUDENT["last_name"]),
            )
            student = db.fetch_one(
                "SELECT id, email, first_name, last_name FROM students WHERE email = %s",
                (STUDENT["email"],),
            )
        logging.info(f"Retrieved student record: {student}")
    assert student is not None
    assert student["id"] is not None
    assert student["email"] == STUDENT["email"]
    assert student["first_name"] == STUDENT["first_name"]
    assert student["last_name"] == STUDENT["last_name"]


    student_details = db.fetch_all("Select * from students")
    logging.info(f"All student records: {student_details}")

    student_query = db.delete_value("DELETE FROM students WHERE email = %s", (STUDENT["email"],))
    logging.info(f"Deleted student record: {student_query}")