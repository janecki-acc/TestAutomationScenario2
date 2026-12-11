from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    ROWS = (By.CSS_SELECTOR, "tr.success")
    TOTAL = (By.ID, "totalp")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def get_rows(self):
        return self.driver.find_elements(*self.ROWS)

    def wait_for_products(self, count):
        self.wait.until(
            lambda driver: len(
                driver.find_elements(*self.ROWS)
            ) == count
        )

    def get_products(self):
        products = []

        for row in self.get_rows():
            columns = row.find_elements(By.TAG_NAME, "td")

            if len(columns) >= 3:
                products.append({
                    "name": columns[1].text.strip(),
                    "price": int(columns[2].text.strip())
                })

        return products

    def get_total(self):
        text = self.wait.until(
            EC.visibility_of_element_located(
                self.TOTAL
            )
        ).text.strip()

        return int(text)

    def delete_product(self, product_name):

        rows = self.get_rows()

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
                return

        raise AssertionError(
            f"Product not found in cart: {product_name}"
        )

    def wait_for_total(self, expected_total):
        self.wait.until(
            lambda driver: (
                driver.find_element(*self.TOTAL)
                .text.strip() == str(expected_total)
            )
        )