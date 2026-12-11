from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    URL = "https://www.demoblaze.com/index.html"

    SIGN_UP_BUTTON = (By.ID, "signin2")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)

    def get_title(self):
        return self.driver.title

    def is_signup_visible(self):
        element = self.wait.until(
            EC.visibility_of_element_located(
                self.SIGN_UP_BUTTON
            )
        )
        return element.is_displayed()