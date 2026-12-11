from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class CartPage:

    ROWS = (
        By.CSS_SELECTOR,
        "tr.success"
    )

    TOTAL = (
        By.ID,
        "totalp"
    )

    PLACE_ORDER = (
        By.CSS_SELECTOR,
        "button[data-target='#orderModal']"
    )

    ORDER_MODAL = (
        By.ID,
        "orderModal"
    )

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def get_rows(self):

        return self.driver.find_elements(
            *self.ROWS
        )

    def get_product_count(self):

        return len(self.get_rows())

    def wait_for_products(self, count):

        try:

            self.wait.until(
                lambda driver: len(
                    driver.find_elements(
                        *self.ROWS
                    )
                ) == count
            )

        except TimeoutException:

            products = self.get_products()

            raise AssertionError(
                f"Expected {count} products, "
                f"found {len(products)}: {products}"
            )

    def get_products(self):

        products = []

        for row in self.get_rows():

            columns = row.find_elements(
                By.TAG_NAME,
                "td"
            )

            if len(columns) < 3:
                continue

            products.append({
                "name": columns[1].text.strip(),
                "price": int(
                    columns[2].text.strip()
                )
            })

        return products

    def get_total(self):

        text = self.wait.until(
            EC.visibility_of_element_located(
                self.TOTAL
            )
        ).text.strip()

        return int(text)

    def wait_for_total(self, expected_total):

        try:

            self.wait.until(
                lambda driver: (
                    driver.find_element(
                        *self.TOTAL
                    ).text.strip()
                    == str(expected_total)
                )
            )

        except TimeoutException:

            raise AssertionError(
                f"Expected total {expected_total}, "
                f"actual total {self.get_total()}"
            )

    def delete_product(self, product_name):

        rows = self.get_rows()

        original_count = len(rows)

        for row in rows:

            columns = row.find_elements(
                By.TAG_NAME,
                "td"
            )

            if len(columns) < 3:
                continue

            name = columns[1].text.strip()

            if name == product_name:

                delete_button = row.find_element(
                    By.LINK_TEXT,
                    "Delete"
                )

                delete_button.click()

                try:

                    self.wait.until(
                        EC.staleness_of(row)
                    )

                    self.wait_for_products(
                        original_count - 1
                    )

                except TimeoutException:

                    raise AssertionError(
                        f"Product was not removed: "
                        f"{product_name}"
                    )

                return

        raise AssertionError(
            f"Product not found: {product_name}"
        )

    def place_order(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.PLACE_ORDER
            )
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.ORDER_MODAL
            )
        )