# Automation Framework

A basic Selenium + Pytest automation framework using the Page Object Model.

## Project Structure

```text
automation_framework/
|-- config/
|-- data/
|-- locators/
|-- pages/
|-- reports/
|-- tests/
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
```

## Features

- Selenium WebDriver support
- Pytest test execution
- Page Object Model structure
- Config-driven test setup
- Test data separation

## Requirements

- Python 3.12+
- Google Chrome or Mozilla Firefox
- Matching browser driver for offline execution

## Installation

1. Create a virtual environment:

```powershell
python -m venv venv
```

2. Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Configuration

Default settings are in [config/settings.py](/d:/automation_framework/config/settings.py).

Supported environment variables:

- `BASE_URL`
- `BROWSER`
- `IMPLICIT_WAIT`
- `PAGE_LOAD_TIMEOUT`
- `CHROME_BINARY`
- `CHROMEDRIVER_PATH`
- `FIREFOX_BINARY`
- `GECKODRIVER_PATH`

Example:

```powershell
$env:BASE_URL="https://www.saucedemo.com"
$env:BROWSER="chrome"
$env:CHROMEDRIVER_PATH="C:\drivers\chromedriver.exe"
```

## Running Tests

Run all tests:

```powershell
pytest
```

Run a specific test file:

```powershell
pytest tests\test_login_page.py -v
```

## Current Sample

This repo currently includes a sample login test for SauceDemo:

- Valid login scenario
- Invalid login scenario

## Notes

- If no local browser driver is configured, Selenium tests will be skipped in offline environments.
- Update locators, test data, and URLs to match your application under test.
