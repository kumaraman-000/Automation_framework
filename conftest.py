from pathlib import Path

import pytest
from selenium import webdriver
from selenium.common.exceptions import NoSuchDriverException, WebDriverException
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.remote.webdriver import WebDriver

from config.settings import (
    BASE_URL,
    BROWSER,
    CHROME_BINARY,
    CHROMEDRIVER_PATH,
    FIREFOX_BINARY,
    GECKODRIVER_PATH,
    IMPLICIT_WAIT,
    PAGE_LOAD_TIMEOUT,
)


def _existing_path(path_value: str) -> str | None:
    if path_value and Path(path_value).is_file():
        return path_value
    return None


def _build_driver() -> WebDriver:
    browser_name = BROWSER.lower()

    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--start-maximized")
        chrome_binary = _existing_path(CHROME_BINARY)
        if chrome_binary:
            options.binary_location = chrome_binary
        service = ChromeService(executable_path=_existing_path(CHROMEDRIVER_PATH))
        return webdriver.Chrome(service=service, options=options)

    if browser_name == "firefox":
        options = FirefoxOptions()
        firefox_binary = _existing_path(FIREFOX_BINARY)
        if firefox_binary:
            options.binary_location = firefox_binary
        service = FirefoxService(executable_path=_existing_path(GECKODRIVER_PATH))
        return webdriver.Firefox(service=service, options=options)

    raise ValueError(f"Unsupported browser configured: {BROWSER}")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def driver() -> WebDriver:
    try:
        browser = _build_driver()
    except (NoSuchDriverException, WebDriverException) as exc:
        pytest.skip(
            "WebDriver setup failed. Set CHROMEDRIVER_PATH or GECKODRIVER_PATH to a local driver "
            f"binary for offline runs. Original error: {exc}"
        )
    browser.implicitly_wait(IMPLICIT_WAIT)
    browser.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
    yield browser
    browser.quit()
