import os

from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
BROWSER = os.getenv("BROWSER", "chrome")
IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "10"))
PAGE_LOAD_TIMEOUT = int(os.getenv("PAGE_LOAD_TIMEOUT", "30"))
CHROME_BINARY = os.getenv("CHROME_BINARY", r"C:\Program Files\Google\Chrome\Application\chrome.exe")
CHROMEDRIVER_PATH = os.getenv("CHROMEDRIVER_PATH", "")
FIREFOX_BINARY = os.getenv("FIREFOX_BINARY", r"C:\Program Files\Mozilla Firefox\firefox.exe")
GECKODRIVER_PATH = os.getenv("GECKODRIVER_PATH", "")
