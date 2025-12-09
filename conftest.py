import pytest
from defination.login_page import  LoginPage
from defination.settings import Config, DriverManager

@pytest.fixture(scope="class")
def driver():
    driver = DriverManager.get_driver()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

@pytest.fixture
def login_page(driver):
    driver.get(Config.BASE_URL)
    return LoginPage(driver)

@pytest.fixture
def logged_in_driver(driver, login_page):
    """预登录的driver"""
    login_page.login(Config.VALID_USER, Config.PASSWORD)
    return driver

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """为失败测试自动截图"""
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        try:
            driver = item.funcargs["driver"]
            driver.save_screenshot(f"reports/screenshots/{item.name}.png")
        except:
            pass
