import pytest
from pages.login_page import LoginPage
# from pages.inventory_page import InventoryPage
from config import BASE_URL, VALID_USERS

@pytest.mark.parametrize("username,password", VALID_USERS)
def test_user_login_types(driver, username, password):

    login = LoginPage(driver)
    # inventory = InventoryPage(driver)

    login.open(BASE_URL)
    login.login(username, password)

    if username == "locked_out_user":
        assert "locked out" in login.get_error_message()
    else:
        assert "inventory" in driver.current_url