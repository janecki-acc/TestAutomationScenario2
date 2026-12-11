from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductPage:

    HOME = (
        By.CSS_SELECTOR,
        "a[href='index.html']"
    )

    LAPTOPS = (By.LINK_TEXT, "Laptops")

    MONITORS = (By.LINK_TEXT, "Monitors")

    MACBOOK = (
        By.CSS_SELECTOR,
        "a[href='prod.html?idp_=11']"
    )

    APPLE_MONITOR = (
        By.CSS_SELECTOR,
        "a[href='prod.html?idp_=10']"
    )

    PRODUCT_NAME = (
        By.CSS_SELECTOR,
        "h2.name"
    )

    PRODUCT_PRICE = (
        By.CSS_SELECTOR,
        "h3.price-container"
    )

    MACBOOK_ADD = (
        By.CSS_SELECTOR,
        "a[onclick='addToCart(11)']"
    )

    MONITOR_ADD = (
        By.CSS_SELECTOR,
        "a[onclick='addToCart(10)']"
    )

    CART = (By.ID, "cartur")

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def click(self, locator):

        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def open_home(self):

        self.click(self.HOME)

        self.wait.until(
            EC.visibility_of_element_located(
                self.LAPTOPS
            )
        )

    def open_macbook(self):

        self.click(self.LAPTOPS)

        self.wait.until(
            EC.element_to_be_clickable(
                self.MACBOOK
            )
        ).click()

        self.wait.until(
            EC.text_to_be_present_in_element(
                self.PRODUCT_NAME,
                "MacBook air"
            )
        )

    def open_monitor(self):

        self.click(self.MONITORS)

        self.wait.until(
            EC.element_to_be_clickable(
                self.APPLE_MONITOR
            )
        ).click()

        self.wait.until(
            EC.text_to_be_present_in_element(
                self.PRODUCT_NAME,
                "Apple monitor 24"
            )
        )

    def get_product_name(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.PRODUCT_NAME
            )
        ).text.strip()

    def get_product_price(self):

        text = self.wait.until(
            EC.visibility_of_element_located(
                self.PRODUCT_PRICE
            )
        ).text

        return int(
            text.split("$")[1].split()[0]
        )

    def add_to_cart(self, locator):

        self.click(locator)

        alert = self.wait.until(
            EC.alert_is_present()
        )

        text = alert.text

        alert.accept()

        return text

    def add_macbook(self):

        return self.add_to_cart(
            self.MACBOOK_ADD
        )

    def add_monitor(self):

        return self.add_to_cart(
            self.MONITOR_ADD
        )

    def open_cart(self):

        self.click(self.CART)

        self.wait.until(
            EC.url_contains("cart.html")
        )