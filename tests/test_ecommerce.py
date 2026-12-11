from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.contact_page import ContactPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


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

        print("Signup validation passed")

    def test_successful_signup(self, driver):

        home_page = HomePage(driver)

        username = home_page.generate_username()
        password = "TestPassword123!"

        home_page.open()
        home_page.open_signup()

        home_page.fill_signup(username, password)
        home_page.submit_signup()

        alert_text = home_page.get_alert_text()

        assert "Sign up successful." in alert_text

        print(f"Registered user: {username}")

    def test_registration_login_and_contact(self, driver):

        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        contact_page = ContactPage(driver)

        username = home_page.generate_username()
        password = "TestPassword123!"

        home_page.open()

        # Registration
        home_page.open_signup()
        home_page.fill_signup(username, password)
        home_page.submit_signup()

        alert_text = home_page.get_alert_text()
        assert "Sign up successful." in alert_text

        # Login
        login_page.login(username, password)

        welcome = login_page.get_welcome_message()
        assert username in welcome

        # Contact
        contact_page.open_contact()

        contact_page.fill_contact_form(
            email="test@example.com",
            name="Automation Tester",
            message="Automated contact message from Test002"
        )

        alert_text = contact_page.submit_contact()

        assert "Thanks for the message" in alert_text

        print("Registration, login and contact passed")

    def test_shopping_cart(self, driver):

        home_page = HomePage(driver)
        product_page = ProductPage(driver)
        cart_page = CartPage(driver)

        # STEP 1 - Open homepage
        home_page.open()

        # STEP 2 - Open MacBook air
        product_page.open_macbook()

        assert product_page.get_product_name() == "MacBook air"
        assert product_page.get_product_price() == 700

        # STEP 3 - Add MacBook to cart
        alert_text = product_page.add_macbook()

        assert "Product added" in alert_text

        print("MacBook air added to cart")

        # STEP 4 - Return home
        product_page.open_home()

        # STEP 5 - Open Apple monitor
        product_page.open_monitor()

        assert (
            product_page.get_product_name()
            == "Apple monitor 24"
        )

        assert product_page.get_product_price() == 400

        # STEP 6 - Add first monitor
        alert_text = product_page.add_monitor()

        assert "Product added" in alert_text

        # STEP 7 - Add second monitor
        alert_text = product_page.add_monitor()

        assert "Product added" in alert_text

        print("Two Apple monitors added to cart")

        # STEP 8 - Open cart
        product_page.open_cart()

        # STEP 9 - Verify three products
        cart_page.wait_for_products(3)

        products = cart_page.get_products()

        names = [product["name"] for product in products]

        assert names.count("MacBook air") == 1
        assert names.count("Apple monitor 24") == 2

        # STEP 10 - Verify total
        cart_page.wait_for_total(1500)

        assert cart_page.get_total() == 1500

        assert sum(
            product["price"] for product in products
        ) == 1500

        print("Cart total verified: $1500")

        # STEP 11 - Remove one monitor
        cart_page.delete_product("Apple monitor 24")

        # STEP 12 - Verify updated cart
        cart_page.wait_for_products(2)

        updated_products = cart_page.get_products()

        updated_names = [
            product["name"]
            for product in updated_products
        ]

        assert updated_names.count("MacBook air") == 1
        assert updated_names.count("Apple monitor 24") == 1

        # STEP 13 - Verify updated total
        cart_page.wait_for_total(1100)

        assert cart_page.get_total() == 1100

        assert sum(
            product["price"]
            for product in updated_products
        ) == 1100

        print("Updated cart total verified: $1100")

        print("Shopping cart test PASSED")