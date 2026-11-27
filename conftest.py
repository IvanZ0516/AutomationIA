import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.settings import HEADLESS, TIMEOUT


@pytest.fixture
def driver():
    """Inicializa Chrome y lo cierra al terminar el test."""
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(0)
    driver.set_page_load_timeout(TIMEOUT)
    yield driver
    driver.quit()
