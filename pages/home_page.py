import uuid

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class HomePage:

    URL = "https://www.demoblaze.com/index.html"

    SIGN_UP_BUTTON = (By.ID, "signin2")

    SIGN_UP_MODAL = (By.ID, "signInModal")

    SIGN_UP_USERNAME = (By.ID, "sign-username")

    SIGN_UP_PASSWORD = (By.ID, "sign-password")

    SIGN_UP_SUBMIT = (
        By.CSS_SELECTOR,
        "#signInModal .btn-primary"
    )

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 25)

    def open(self):

        self.driver.get(self.URL)

        self.wait.until(
            EC.visibility_of_element_located(
                self.SIGN_UP_BUTTON
            )
        )

    def get_title(self):

        return self.driver.title

    def is_signup_visible(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.SIGN_UP_BUTTON
            )
        ).is_displayed()

    def open_signup(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.SIGN_UP_BUTTON
            )
        ).click()

        try:

            self.wait.until(
                EC.visibility_of_element_located(
                    self.SIGN_UP_MODAL
                )
            )

            self.wait.until(
                EC.visibility_of_element_located(
                    self.SIGN_UP_USERNAME
                )
            )

        except TimeoutException:

            raise AssertionError(
                "Signup modal did not become visible"
            )

    def fill_signup(self, username, password):

        username_field = self.wait.until(
            EC.visibility_of_element_located(
                self.SIGN_UP_USERNAME
            )
        )

        username_field.clear()
        username_field.send_keys(username)

        password_field = self.wait.until(
            EC.visibility_of_element_located(
                self.SIGN_UP_PASSWORD
            )
        )

        password_field.clear()
        password_field.send_keys(password)

    def submit_signup(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.SIGN_UP_SUBMIT
            )
        ).click()

    def get_alert_text(self):

        alert = self.wait.until(
            EC.alert_is_present()
        )

        text = alert.text

        alert.accept()

        return text

    @staticmethod
    def generate_username():

        return f"testuser_{uuid.uuid4().hex[:12]}"