import os
from dataclasses import dataclass
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service
@dataclass
class Config:
    BASE_URL = "https://www.saucedemo.com"
    VALID_USER = "standard_user"
    LOCKED_USER = "locked_out_user"
    PROBLEM_USER = "problem_user"
    PASSWORD = "secret_sauce"
    TIMEOUT = 10
    HEADLESS = os.getenv("HEADLESS", "False").lower() == "true"
    BROWSER = os.getenv("BROWSER", "firefox")


class DriverManager:
    @staticmethod
    def get_driver():
        if Config.BROWSER.lower() == "chrome":
            options = Options()
            if Config.HEADLESS:
                options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--window-size=1920,1080")
            return webdriver.Chrome(options=options)

        elif Config.BROWSER.lower() == "firefox":
            options = FirefoxOptions()
            if Config.HEADLESS:
                options.add_argument("--headless")
            return webdriver.Firefox(service=Service(GeckoDriverManager().install()), options=options)

        else:
            raise ValueError(f"Unsupported browser: {Config.BROWSER}")