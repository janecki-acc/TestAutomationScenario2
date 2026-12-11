import pytest

from selenium import webdriver
from selenium.webdriver.edge.options import Options


@pytest.fixture
def driver():

    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Edge(options=options)

    driver.implicitly_wait(5)

    yield driver

    driver.quit()