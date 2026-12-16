# Python-selenium10
Automation tetscases

## MySQL database connection

See [DATABASE_CONNECTION_GUIDE.md](DATABASE_CONNECTION_GUIDE.md) for step-by-step
setup, configuration, script usage, pytest integration, and troubleshooting.

Install the project dependencies, including the MySQL connector:

```powershell
python -m pip install -r requirements.txt
```

The helper defaults to a local MySQL server at `localhost:3306` with username
`root` and password `root`. Pass a database name to select it. You can also
override settings with `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_USER`,
`MYSQL_PASSWORD`, and `MYSQL_DATABASE` environment variables. Change the local
default password to match your MySQL installation; do not use development
credentials in production.

Example for a Python script or pytest test:

```python
from util import DatabaseConnection

with DatabaseConnection(database="your_database") as db:
	rows = db.fetch_all("SELECT id, name FROM users WHERE active = %s", (1,))
	print(rows)
```

Use `db.execute(sql, params)` for insert/update/delete statements; it commits
successful writes and returns the affected row count. The helper rolls back a
failed statement and closes its connection when leaving the `with` block.

## Install dependencies and generate an HTML report

From the project directory, install the dependencies:

```powershell
python -m pip install -r requirements.txt
```

Run the test suite and write a self-contained HTML report to `report.html`:

```powershell
python -m pytest --html=report.html --self-contained-html
```

Open `report.html` in a browser to view the results.

## Extent-style HTML test report

ExtentReports does not provide an official package for Python. This framework uses `pytest-html-reporter`, which provides a dashboard-style HTML report with pass/fail/skip charts, logs, test details, and screenshots.

Install dependencies and run the suite:

```powershell
python -m pip install -r requirements.txt
python -m pytest --browser chrome
```

The report is generated at:

```text
reports/Extent_Report.html
```

For a custom report name:

```powershell
python -m pytest --browser chrome --html-report=reports/Custom_Report.html
```

Use `--browser firefox` or `--browser edge` when the corresponding browser driver is available.

## Allure report

The framework collects Allure results automatically in `reports/allure-results`.

Run the tests:

```powershell
python -m pytest --browser chrome
```

Generate and open the Allure HTML report with the Allure command-line tool:

```powershell
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

Failure screenshots and screenshots attached through `attach_screenshot(...)` are included automatically in Allure results.

How to push code into repo
prequisites:
1. Install git respective OS(latest)
2. Create github account
3. Create repository (provde any name)
     1. click on profile
	 2.click repositories tab from menu
     3. click on New button(green new button right sde top)
	 4. provide repository name(ex: technosanta)
	 5. click add ReadME file radio button (ON)
	 6.check config needed according to your project requirememts
	 7.Click on create repository button on below
4. Go to your recent created repositories
5. By default selected main brnch left side top showing branch
6. clone project by click Code button on right top side (green button) -> HTTPS selected -> copy URL
7. Go to folder in your system -> Create Folder for project(ex: Python_selenium_pytest)
8. right click mouse and click on "open Git Bash Here"
9. provde command - git clone <copied URL above> (ex: https://github.com/technosanta/Python-selenium10.git)
10. Clone Done wit 100% message successfully

Next Options

1. Modified ReadMe.md file
2. check status of git 
    # command - 'git status'
			On branch python_repo
			Your branch is up to date with 'origin/python_repo'.
			Changes not staged for commit:
			  (use "git add <file>..." to update what will be committed)
			  (use "git restore <file>..." to discard changes in working directory)
					# modified:   README.md
			no changes added to commit (use "git add" and/or "git commit -a")
3. Want add code into repo whatever modified file - command to povide 3 steps for pushing code into repo
    commands :
	          # git add .   - adding all changed file
			  # git commit -m "updated ReadMe.md for repo steps"   - committed message had to mention
			  # git push      - pushing code to your branch(main)
4. Push is completed successfully

5. create pull request steps
    navigate to your repo <technosanta>
	click on compare and pull request button
	give description and header
	select assignee for review
	If reviewer has provided comment resolve from local system and pushed code branch.
        successfully cloned the project.
