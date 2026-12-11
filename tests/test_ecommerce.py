from pages.home_page import HomePage


def test_open_ecommerce_homepage(driver):

    home_page = HomePage(driver)

    home_page.open()

    assert "STORE" in home_page.get_title().upper()

    assert home_page.is_signup_visible()


def test_signup_validation(driver):

    home_page = HomePage(driver)

    home_page.open()

    home_page.open_signup()

    home_page.fill_signup(
        username="testuser",
        password=""
    )

    home_page.submit_signup()

    alert_text = home_page.get_alert_text()

    assert "Please fill out Username and Password." in alert_text


def test_successful_signup(driver):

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

    print(f"Registered username: {username}")