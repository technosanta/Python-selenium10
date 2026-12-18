# Allure Report Setup in PyCharm

This document explains how to add Allure to an existing Selenium and pytest framework in PyCharm, collect test results, and open a visual HTML report.

## What Allure Requires

Allure reporting has two parts:

1. **Allure pytest adapter** — installs inside the Python virtual environment and collects test results.
2. **Allure command-line tool** — converts collected result files into an HTML report.

Allure also requires Java and Node.js on Windows.

## Step 1: Open the Project in PyCharm

1. Open PyCharm.
2. Select **File > Open**.
3. Open the `Python-selenium10` project folder.
4. Open **View > Tool Windows > Terminal**.
5. Make sure the terminal working directory is the project root.

## Step 2: Configure the PyCharm Python Interpreter

1. Open **File > Settings**.
2. Select **Project: Python-selenium10 > Python Interpreter**.
3. Choose the project's virtual environment interpreter.

Typical interpreter path:

```text
D:\Python\Python_selenium_pytest\Python-selenium10\.venv\Scripts\python.exe
```

Apply and close the settings window.

## Step 3: Install the Allure Pytest Adapter

Run this command in the PyCharm terminal:

```powershell
python -m pip install allure-pytest
```

For a framework where packages are installed from `requirements.txt`, add this line:

```text
allure-pytest
```

The completed requirements file should include:

```text
selenium
pytest
pandas
openpyxl
pytest-html
pytest-html-reporter
webdriver-manager
pytest-xdist
allure-pytest
```

Install the complete requirements file:

```powershell
python -m pip install -r requirements.txt
```

Verify that Allure pytest is installed:

```powershell
python -m pip show allure-pytest
```

## Step 4: Configure Allure in pytest.ini

Open `pytest.ini` and add Allure options to `addopts`:

```ini
[pytest]
addopts = -v --tb=short --alluredir=reports/allure-results --clean-alluredir
```

The options mean:

- `-v` — display verbose test names.
- `--tb=short` — show concise traceback details.
- `--alluredir=reports/allure-results` — store Allure result files in this folder.
- `--clean-alluredir` — clear old Allure results before every run.

A complete configuration may look like this:

```ini
[pytest]
testpaths = test_cases
python_files = test_*.py *_test.py
python_classes = Test*
python_functions = test_* 

addopts = -v --tb=short --alluredir=reports/allure-results --clean-alluredir

log_cli = true
log_cli_level = INFO

markers =
    sanity: sanity tests
    regression: regression tests
```

No extra Allure import is required for basic pytest result collection. `allure-pytest` registers itself as a pytest plugin.

## Step 5: Attach Screenshots to Allure

Screenshots can be attached using Allure's attachment function.

Import Allure in `conftest.py`:

```python
import allure
```

Attach a screenshot:

```python
allure.attach(
    screenshot_bytes,
    name="Failure Screenshot",
    attachment_type=allure.attachment_type.PNG,
)
```

This framework attaches screenshots automatically when a test fails:

```python
screenshot_bytes = screenshot_path.read_bytes()
allure.attach(
    screenshot_bytes,
    name="Failure Screenshot",
    attachment_type=allure.attachment_type.PNG,
)
```

The framework also supports manual screenshots through `attach_screenshot`:

```python
def test_browser_flow(driver, attach_screenshot):
    attach_screenshot("Main Page")
```

This screenshot is saved in `reports/screenshots` and attached to Allure results.

## Step 6: Add Allure Features to Tests

Allure supports named features and scenarios. Example:

```python
import allure


@allure.feature("Browser Windows")
@allure.story("Open New Tab")
@allure.severity(allure.severity_level.CRITICAL)
def test_browser_windows_pom_flow(driver):
    with allure.step("Open the browser windows page"):
        driver.get("https://example.com")

    with allure.step("Verify the page title"):
        assert "Example" in driver.title
```

Available severity levels include:

- `BLOCKER`
- `CRITICAL`
- `NORMAL`
- `MINOR`
- `TRIVIAL`

## Step 7: Install Java

Allure's command-line application requires Java.

1. Install Java 17 or later.
2. Open a new terminal.
3. Verify Java:

```powershell
java -version
```

If Java is not found, configure `JAVA_HOME` and add Java's `bin` folder to `PATH`.

## Step 8: Install the Allure Command-Line Tool

Allure CLI can be installed through npm.

Check Node.js:

```powershell
node --version
npm --version
```

Install Allure CLI:

```powershell
npm install -g allure-commandline
```

Close and reopen the PyCharm terminal if the command is not immediately recognized.

Verify installation:

```powershell
allure --version
```

## Step 9: Run Tests from PyCharm

### Run using the terminal

```powershell
python -m pytest --browser chrome
```

Run one test:

```powershell
python -m pytest test_cases/test_luanch_url.py::test_page_title --browser chrome
```

Run tests marked in pytest.ini:

```powershell
python -m pytest -m sanity
python -m pytest -m regression
```

### Run using the PyCharm Run Configuration

1. Select **Run > Edit Configurations**.
2. Click **+**.
3. Select **Python tests > pytest**.
4. Set **Working directory** to the project root.
5. Set **Target** to `test_cases` or a specific test file.
6. Add `--browser chrome` in **Additional arguments** if needed.
7. Click **Run** or **Debug**.

After the run, Allure result files are written to:

```text
reports/allure-results
```

## Step 10: Generate the Allure HTML Report

Run in the PyCharm terminal:

```powershell
allure generate reports/allure-results -o reports/allure-report --clean
```

The generated report is stored at:

```text
reports/allure-report
```

Open the report:

```powershell
allure open reports/allure-report
```

Allure starts a local web server and opens the report in the default browser.

## Step 11: Run Tests and Generate the Report in One Sequence

```powershell
python -m pytest --browser chrome
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

For a complete report refresh:

```powershell
Remove-Item -Recurse -Force reports/allure-results, reports/allure-report -ErrorAction SilentlyContinue
python -m pytest --browser chrome
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

## Understanding the Report

The Allure report usually displays:

- **Overview** — pass, fail, skip, unknown, and broken counts
- **Suites** — test modules and test cases
- **Graphs** — result and duration charts
- **Behaviors** — feature and story grouping
- **Packages** — tests grouped by package
- **Timeline** — test execution timeline
- **Attachments** — screenshots and logs

## Troubleshooting

### Allure result files are not created

Check that `allure-pytest` is installed:

```powershell
python -m pip show allure-pytest
```

Verify `pytest.ini` contains `--alluredir=reports/allure-results --clean-alluredir`.

Run collection:

```powershell
python -m pytest --collect-only -q
```

The output should show the Allure plugin, for example:

```text
plugins: allure-pytest-2.16.2
```

### Allure command is not recognized

1. Close and reopen PyCharm.
2. Run `npm config get prefix`.
3. Add the npm global folder to Windows `PATH`.
4. Open a new PyCharm terminal.
5. Verify `allure --version`.

### Java is not recognized

Install Java 17 or newer and restart PyCharm. Verify:

```powershell
java -version
```

### Report shows old test data

Delete old report files and rerun:

```powershell
Remove-Item -Recurse -Force reports/allure-results, reports/allure-report -ErrorAction SilentlyContinue
python -m pytest --browser chrome
allure generate reports/allure-results -o reports/allure-report --clean
```

### Browser test does not start

- Confirm Chrome, Firefox, or Edge is installed.
- Verify the browser option:

```powershell
python -m pytest --browser chrome
python -m pytest --browser firefox
python -m pytest --browser edge
```

- Check internet access if Selenium Manager or WebDriver Manager must download a driver.

## Final File Structure

```text
Python-selenium10/
├── pytest.ini
├── requirements.txt
├── conftest.py
├── test_cases/
├── reports/
│   ├── allure-results/
│   ├── allure-report/
│   └── screenshots/
└── ALLURE_REPORT_SETUP.md
```

## Summary

1. Install `allure-pytest` in the PyCharm virtual environment.
2. Add `--alluredir=reports/allure-results --clean-alluredir` to `pytest.ini`.
3. Attach screenshots using `allure.attach`.
4. Run pytest tests.
5. Install Java and Allure CLI.
6. Generate the HTML report with `allure generate`.
7. Open it with `allure open`.

