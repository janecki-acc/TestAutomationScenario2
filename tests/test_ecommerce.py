import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.contact_page import ContactPage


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

        home_page.fill_signup(
            username=username,
            password=password
        )

        home_page.submit_signup()

        alert_text = home_page.get_alert_text()

        assert "Sign up successful." in alert_text

        print(f"User registered successfully: {username}")


    def test_registration_login_and_contact(self, driver):

        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        contact_page = ContactPage(driver)

        username = home_page.generate_username()
        password = "TestPassword123!"

        # STEP 1 - Open homepage
        home_page.open()

        # STEP 2 - Open signup form
        home_page.open_signup()

        # STEP 3 - Register new user
        home_page.fill_signup(
            username=username,
            password=password
        )

        home_page.submit_signup()

        alert_text = home_page.get_alert_text()

        assert "Sign up successful." in alert_text

        print(f"Registered user: {username}")

        # STEP 4 - Login
        login_page.login(
            username=username,
            password=password
        )

        welcome_message = login_page.get_welcome_message()

        assert username in welcome_message

        print(f"Login successful: {welcome_message}")

        # STEP 5 - Open contact form
        contact_page.open_contact()

        # STEP 6 - Fill contact form
        contact_page.fill_contact_form(
            email="test@example.com",
            name="Automation Tester",
            message="Automated contact message from Test002"
        )

        # STEP 7 - Send message
        alert_text = contact_page.submit_contact()

        assert "Thanks for the message" in alert_text

        print(f"Contact message sent: {alert_text}")