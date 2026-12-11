import re

from datetime import datetime

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OrderPage:

    ORDER_MODAL = (By.ID, "orderModal")

    NAME = (By.ID, "name")
    COUNTRY = (By.ID, "country")
    CITY = (By.ID, "city")
    CARD = (By.ID, "card")
    MONTH = (By.ID, "month")
    YEAR = (By.ID, "year")

    PURCHASE = (
        By.CSS_SELECTOR,
        "#orderModal button[onclick='purchaseOrder()']"
    )

    SUCCESS_MODAL = (
        By.CSS_SELECTOR,
        ".sweet-alert.showSweetAlert"
    )

    SUCCESS_TITLE = (
        By.CSS_SELECTOR,
        ".sweet-alert h2"
    )

    SUCCESS_DETAILS = (
        By.CSS_SELECTOR,
        ".sweet-alert p.lead"
    )

    SUCCESS_OK = (
        By.CSS_SELECTOR,
        ".sweet-alert button.confirm"
    )

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def fill_field(self, locator, value):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(value)

    def fill_order_form(
        self,
        name,
        country,
        city,
        card,
        month,
        year
    ):

        self.wait.until(
            EC.visibility_of_element_located(
                self.ORDER_MODAL
            )
        )

        self.fill_field(self.NAME, name)
        self.fill_field(self.COUNTRY, country)
        self.fill_field(self.CITY, city)
        self.fill_field(self.CARD, card)
        self.fill_field(self.MONTH, month)
        self.fill_field(self.YEAR, year)

    def purchase(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.PURCHASE
            )
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.SUCCESS_MODAL
            )
        )

    def get_success_title(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.SUCCESS_TITLE
            )
        ).text.strip()

    def get_order_details(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.SUCCESS_DETAILS
            )
        ).text

    def get_order_amount(self):

        details = self.get_order_details()

        match = re.search(
            r"Amount:\s*(\d+)\s*USD",
            details
        )

        if not match:

            raise AssertionError(
                f"Amount not found: {details}"
            )

        return int(match.group(1))

    def get_order_date(self):

        details = self.get_order_details()

        match = re.search(
            r"Date:\s*(\d{1,2}/\d{1,2}/\d{4})",
            details
        )

        if not match:

            raise AssertionError(
                f"Date not found: {details}"
            )

        return datetime.strptime(
            match.group(1),
            "%d/%m/%Y"
        ).date()

    def close_confirmation(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.SUCCESS_OK
            )
        ).click()

        self.wait.until(
            EC.invisibility_of_element_located(
                self.SUCCESS_MODAL
            )
        )