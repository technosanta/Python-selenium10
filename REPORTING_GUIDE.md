# Selenium Framework Reporting Guide

This guide explains how to run tests and generate Extent-style and Allure HTML reports step by step in **PyCharm**.

## Running in PyCharm

1. Open **PyCharm**.
2. Select **File > Open** and open the `Python-selenium10` project folder.
3. Open **PyCharm Settings/Preferences**.
4. Select **Project: Python-selenium10 > Python Interpreter**.
5. Choose the project's `.venv` interpreter.
6. Open the PyCharm Terminal.
7. Activate the virtual environment and run commands from the project folder.

### Configure pytest in PyCharm

1. Open **Run > Edit Configurations**.
2. Click **Add New Configuration > Python tests > pytest**.
3. Set **Target** to the project directory or one test file.
4. Set **Working directory** to the project root.
5. Add `--browser chrome` to **Additional arguments** if Chrome is required.
6. Click **Run** or **Debug**.

The generated reports are still available in the project's `reports` folder inside PyCharm's Project tool window.

## 1. Open the Project

Open `Python-selenium10` in Visual Studio Code or your terminal.

```powershell
cd D:\Python\Python_selenium_pytest\Python-selenium10
```

## 2. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 3. Install Required Packages

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 4. Run the Complete Test Suite

```powershell
python -m pytest
```

Run tests in a specific browser:

```powershell
python -m pytest --browser chrome
python -m pytest --browser firefox
python -m pytest --browser edge
```

Run one test file:

```powershell
python -m pytest test_cases/test_luanch_url.py
```

Run one test case:

```powershell
python -m pytest test_cases/test_luanch_url.py::test_page_title
```

## 5. Extent-Style HTML Report

This framework uses `pytest-html-reporter`, which creates an Extent-style dashboard report.

The default report location is:

```text
reports/Extent_Report.html
```

Open the report in a browser.

To generate it with a custom filename:

```powershell
python -m pytest --browser chrome --html-report=reports/My_Custom_Report.html
```

The report contains:

- Passed, failed, skipped, and error totals
- Test names and execution details
- Browser and environment information
- Captured log messages
- Screenshots for failed tests
- Execution duration

## 6. Allure Report Results

Allure is configured with `allure-pytest`. Test results are stored as JSON files in:

```text
reports/allure-results
```

Running tests automatically creates or cleans these result files because `pytest.ini` uses:

```text
--alluredir=reports/allure-results --clean-alluredir
```

## 7. Install Allure Command-Line Tool

Allure requires Java and Node.js for this Windows setup.

Check Java:

```powershell
java -version
```

Check Node.js:

```powershell
node --version
```

Install Allure CLI:

```powershell
npm install -g allure-commandline
```

Verify installation:

```powershell
allure --version
```

## 8. Generate Allure HTML Report

After running tests:

```powershell
allure generate reports/allure-results -o reports/allure-report --clean
```

The generated report is stored in:

```text
reports/allure-report
```

Open the report:

```powershell
allure open reports/allure-report
```

Allure opens a local server and the report appears in the browser.

## 9. Generate Both Reports Together

Run this sequence:

```powershell
python -m pytest --browser chrome
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

The Extent-style report is available immediately at:

```text
reports/Extent_Report.html
```

## 10. Screenshots

Failed browser tests automatically capture screenshots and attach them to both reporting systems.

Screenshots are saved under:

```text
reports/screenshots
```

A test can also attach a screenshot manually when using the `attach_screenshot` fixture:

```python
def test_example(driver, attach_screenshot):
    attach_screenshot("Example_Step")
```

## 11. Troubleshooting

### Allure is not recognized

Close and reopen PowerShell, then verify:

```powershell
npm config get prefix
allure --version
```

If required, open a new terminal because PATH changes may need a new session.

### Java is not recognized

Install Java 17 or newer and set the `JAVA_HOME` environment variable.

### Browser or driver issue

Verify that Chrome, Firefox, or Edge is installed. Update the browser and rerun the test.

### Report is not updated

Delete old output and rerun:

```powershell
Remove-Item -Recurse -Force reports/allure-results, reports/allure-report -ErrorAction SilentlyContinue
python -m pytest --browser chrome
allure generate reports/allure-results -o reports/allure-report --clean
```

## 12. Project Report Files

```text
reports/
├── Extent_Report.html
├── allure-results/
├── allure-report/
└── screenshots/
```

## Summary

1. Install dependencies.
2. Run pytest.
3. Open `reports/Extent_Report.html`.
4. Allure results are saved automatically.
5. Generate the Allure report with `allure generate`.
6. Open the Allure report with `allure open`.

