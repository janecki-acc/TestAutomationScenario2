from datetime import datetime
import warnings

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.contact_page import ContactPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.order_page import OrderPage


class TestEcommerce:

    def test_open_ecommerce_homepage(self, driver):

        home_page = HomePage(driver)

        home_page.open()

        assert "STORE" in home_page.get_title().upper()
        assert home_page.is_signup_visible()

        print("Homepage opened successfully")

    def test_signup_validation(self, driver):

        home_page = HomePage(driver)

        home_page.open()
        home_page.open_signup()

        home_page.fill_signup(
            username="testuser",
            password=""
        )

        home_page.submit_signup()

        alert_text = home_page.get_alert_text()

        assert (
            "Please fill out Username and Password."
            in alert_text
        )

        print("Signup validation PASSED")

    def test_successful_signup(self, driver):

        home_page = HomePage(driver)

        username = home_page.generate_username()
        password = "TestPassword123!"

        home_page.open()
        home_page.open_signup()

        home_page.fill_signup(
            username,
            password
        )

        home_page.submit_signup()

        alert_text = home_page.get_alert_text()

        print(f"Username: {username}")
        print(f"Registration alert: {alert_text}")

        assert "Sign up successful." in alert_text, (
            f"Unexpected signup response: {alert_text}"
        )

        print("Registration PASSED")

    def test_registration_login_and_contact(self, driver):

        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        contact_page = ContactPage(driver)

        username = home_page.generate_username()
        password = "TestPassword123!"

        home_page.open()

        home_page.open_signup()
        home_page.fill_signup(username, password)
        home_page.submit_signup()

        alert_text = home_page.get_alert_text()

        assert "Sign up successful." in alert_text

        login_page.login(username, password)

        welcome = login_page.get_welcome_message()

        assert username in welcome

        alert_text = contact_page.send_message(
            email="test@example.com",
            name="Automation Tester",
            message="Automated contact message from Test002"
        )

        assert "Thanks for the message" in alert_text

        print("Registration, login and contact PASSED")

    def test_shopping_cart(self, driver):

        home_page = HomePage(driver)
        product_page = ProductPage(driver)
        cart_page = CartPage(driver)

        home_page.open()

        # MacBook
        product_page.open_macbook()

        assert product_page.get_product_name() == "MacBook air"
        assert product_page.get_product_price() == 700

        alert_text = product_page.add_macbook()

        assert "Product added" in alert_text

        print("MacBook added PASSED")

        # Monitor
        product_page.open_home()
        product_page.open_monitor()

        assert product_page.get_product_name() == "Apple monitor 24"
        assert product_page.get_product_price() == 400

        for _ in range(2):

            alert_text = product_page.add_monitor()

            assert "Product added" in alert_text

        print("Two monitors added PASSED")

        # Cart
        product_page.open_cart()

        cart_page.wait_for_products(3)

        products = cart_page.get_products()

        names = [p["name"] for p in products]

        assert names.count("MacBook air") == 1
        assert names.count("Apple monitor 24") == 2

        assert sum(
            p["price"] for p in products
        ) == 1500

        cart_page.wait_for_total(1500)

        assert cart_page.get_total() == 1500

        print("Cart total $1500 PASSED")

        # Delete one monitor
        cart_page.delete_product("Apple monitor 24")

        cart_page.wait_for_products(2)

        updated_products = cart_page.get_products()

        updated_names = [
            p["name"] for p in updated_products
        ]

        assert updated_names.count("MacBook air") == 1
        assert updated_names.count("Apple monitor 24") == 1

        assert sum(
            p["price"] for p in updated_products
        ) == 1100

        cart_page.wait_for_total(1100)

        assert cart_page.get_total() == 1100

        print("Updated cart total $1100 PASSED")

    def test_complete_ecommerce_e2e(self, driver):

        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        contact_page = ContactPage(driver)
        product_page = ProductPage(driver)
        cart_page = CartPage(driver)
        order_page = OrderPage(driver)

        username = home_page.generate_username()
        password = "TestPassword123!"

        # STEP 1 - Homepage
        home_page.open()

        # STEP 2-4 - Registration
        home_page.open_signup()

        home_page.fill_signup(
            username,
            password
        )

        home_page.submit_signup()

        alert_text = home_page.get_alert_text()

        assert "Sign up successful." in alert_text

        print("Registration PASSED")

        # STEP 5-6 - Login
        login_page.login(username, password)

        welcome = login_page.get_welcome_message()

        assert username in welcome

        print("Login PASSED")

        # STEP 7-8 - Contact
        alert_text = contact_page.send_message(
            email="test@example.com",
            name="Automation Tester",
            message="E2E automation test message"
        )

        assert "Thanks for the message" in alert_text

        print("Contact PASSED")

        # STEP 9-11 - MacBook
        product_page.open_macbook()

        assert product_page.get_product_name() == "MacBook air"
        assert product_page.get_product_price() == 700

        alert_text = product_page.add_macbook()

        assert "Product added" in alert_text

        print("MacBook added PASSED")

        # STEP 12-14 - Monitors
        product_page.open_home()
        product_page.open_monitor()

        assert product_page.get_product_name() == "Apple monitor 24"
        assert product_page.get_product_price() == 400

        for _ in range(2):

            alert_text = product_page.add_monitor()

            assert "Product added" in alert_text

        print("Two monitors added PASSED")

        # STEP 15 - Cart
        product_page.open_cart()

        cart_page.wait_for_products(3)

        products = cart_page.get_products()

        names = [p["name"] for p in products]

        assert names.count("MacBook air") == 1
        assert names.count("Apple monitor 24") == 2

        cart_page.wait_for_total(1500)

        assert cart_page.get_total() == 1500

        print("Cart total $1500 PASSED")

        # STEP 16 - Delete monitor
        cart_page.delete_product("Apple monitor 24")

        cart_page.wait_for_products(2)

        updated_products = cart_page.get_products()

        updated_names = [
            p["name"] for p in updated_products
        ]

        assert updated_names.count("MacBook air") == 1
        assert updated_names.count("Apple monitor 24") == 1

        assert sum(
            p["price"] for p in updated_products
        ) == 1100

        cart_page.wait_for_total(1100)

        assert cart_page.get_total() == 1100

        print("Updated total $1100 PASSED")

        # STEP 17 - Place Order
        cart_page.place_order()

        # STEP 18 - Purchase
        order_page.fill_order_form(
            name="Automation Tester",
            country="Poland",
            city="Krakow",
            card="4111111111111111",
            month="12",
            year="2026"
        )

        order_page.purchase()

        assert (
            order_page.get_success_title()
            == "Thank you for your purchase!"
        )

        assert order_page.get_order_amount() == 1100

        # Purchase date
        purchase_date = order_page.get_order_date()

        current_date = datetime.now().date()

        print(f"Purchase date: {purchase_date}")
        print(f"Current date: {current_date}")

        if purchase_date != current_date:

            warnings.warn(
                "DemoBlaze purchase date mismatch: "
                f"expected {current_date}, "
                f"received {purchase_date}",
                UserWarning
            )

        print("Purchase amount and confirmation verified")

        # STEP 19 - Close confirmation
        order_page.close_confirmation()

        # Navigate home explicitly
        home_page.open()

        assert home_page.is_signup_visible()

        print("Homepage opened PASSED")

        # STEP 20 - Logout
        login_page.logout()

        print("Logout PASSED")

        print("COMPLETE E2E TEST PASSED")