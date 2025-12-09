from defination.settings import Config
from defination.data import read_csv
import pytest


class TestLogin:

    @pytest.mark.login
    @pytest.mark.parametrize(
        "username,password,expected",
        read_csv("ddt_test_login.csv")
    )
    #@pytest.mark.parametrize("username,password,expected", [(Config.VALID_USER, Config.PASSWORD,True),("invalid_user", Config.PASSWORD, False), ("", Config.PASSWORD, False), (Config.VALID_USER, "", False)])
    def test_login(self, login_page, username, password, expected):
        login_page.login(username, password)
        print(login_page.get_error_message())
        assert expected in login_page.get_error_message()
        # if expected:
        #     assert "inventory.html" in login_page.driver.current_url
        # else:
        #     assert login_page.is_error_displayed()

    @pytest.mark.login
    def test_locked_user_login(self, login_page):
        login_page.login(Config.VALID_USER, Config.PASSWORD)
        assert "inventory.html" in login_page.driver.current_url