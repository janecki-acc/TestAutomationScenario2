from pages.home_page import HomePage


def test_open_ecommerce_homepage(driver):

    home_page = HomePage(driver)

    home_page.open()

    assert "STORE" in home_page.get_title().upper()

    assert home_page.is_signup_visible()