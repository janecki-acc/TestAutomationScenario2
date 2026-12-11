from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class LoginPage:

    LOGIN_BUTTON = (By.ID, "login2")

    LOGIN_MODAL = (By.ID, "logInModal")

    USERNAME = (By.ID, "loginusername")

    PASSWORD = (By.ID, "loginpassword")

    LOGIN_SUBMIT = (
        By.CSS_SELECTOR,
        "#logInModal .btn-primary"
    )

    WELCOME = (By.ID, "nameofuser")

    LOGOUT = (By.ID, "logout2")

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def login(self, username, password):

        self.wait.until(
            EC.element_to_be_clickable(
                self.LOGIN_BUTTON
            )
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.LOGIN_MODAL
            )
        )

        username_field = self.wait.until(
            EC.visibility_of_element_located(
                self.USERNAME
            )
        )

        username_field.clear()
        username_field.send_keys(username)

        password_field = self.wait.until(
            EC.visibility_of_element_located(
                self.PASSWORD
            )
        )

        password_field.clear()
        password_field.send_keys(password)

        self.wait.until(
            EC.element_to_be_clickable(
                self.LOGIN_SUBMIT
            )
        ).click()

        try:

            self.wait.until(
                EC.text_to_be_present_in_element(
                    self.WELCOME,
                    username
                )
            )

        except TimeoutException:

            alert_text = None

            try:
                alert = self.driver.switch_to.alert
                alert_text = alert.text
                alert.accept()
            except Exception:
                pass

            raise AssertionError(
                f"Login failed for user {username}. "
                f"Alert: {alert_text}"
            )

    def get_welcome_message(self):

        return self.wait.until(
            EC.visibility_of_element_located(
                self.WELCOME
            )
        ).text.strip()

    def logout(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.LOGOUT
            )
        ).click()

        self.wait.until(
            EC.invisibility_of_element_located(
                self.LOGOUT
            )
        )

        self.wait.until(
            EC.visibility_of_element_located(
                self.LOGIN_BUTTON
            )
        )