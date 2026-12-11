from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ContactPage:

    CONTACT_BUTTON = (By.LINK_TEXT, "Contact")

    CONTACT_MODAL = (By.ID, "exampleModal")

    EMAIL = (By.ID, "recipient-email")

    NAME = (By.ID, "recipient-name")

    MESSAGE = (By.ID, "message-text")

    SEND_BUTTON = (
        By.CSS_SELECTOR,
        "#exampleModal .modal-footer .btn-primary"
    )

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_contact(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.CONTACT_BUTTON
            )
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.CONTACT_MODAL
            )
        )

    def fill_field(self, locator, value):

        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(value)

    def fill_contact_form(self, email, name, message):

        self.fill_field(self.EMAIL, email)
        self.fill_field(self.NAME, name)
        self.fill_field(self.MESSAGE, message)

    def submit_contact(self):

        self.wait.until(
            EC.element_to_be_clickable(
                self.SEND_BUTTON
            )
        ).click()

        alert = self.wait.until(
            EC.alert_is_present()
        )

        alert_text = alert.text

        alert.accept()

        self.wait.until(
            EC.invisibility_of_element_located(
                self.CONTACT_MODAL
            )
        )

        return alert_text

    def send_message(self, email, name, message):

        self.open_contact()

        self.fill_contact_form(
            email=email,
            name=name,
            message=message
        )

        return self.submit_contact()