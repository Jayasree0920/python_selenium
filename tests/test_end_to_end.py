from pages.login_page import LoginPage
# from pages.inventory_page import InventoryPage
# from pages.cart_page import CartPage
# from pages.checkout_page import CheckoutPage
# from pages.complete_page import CompletePage
from config import BASE_URL, PRODUCT_NAME

def test_full_order_flow(driver):

    login = LoginPage(driver)
    # inventory = InventoryPage(driver)
    # cart = CartPage(driver)
    # checkout = CheckoutPage(driver)
    # complete = CompletePage(driver)

    login.open(BASE_URL)
    login.login("standard_user", "secret_sauce")

    # inventory.add_product(PRODUCT_NAME)
    # inventory.go_to_cart()

    # cart.verify_product_in_cart(PRODUCT_NAME)
    # cart.checkout()

    # checkout.fill_details("Jaya", "Bera", "500081")
    # checkout.finish_order()

    # complete.verify_success()
    # complete.back_to_products()

    # Remove product from cart
    # inventory.go_to_cart()
    # cart.remove_product()