import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from config.settings import CI, HEADLESS, TIMEOUT


@pytest.fixture
def driver(request):
    """Inicializa Chrome (headless en CI) y lo cierra al terminar el test."""
    options = Options()
    if HEADLESS or CI:
        # Modo headless para pipelines y ejecución sin UI
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,800")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(0)
    driver.set_page_load_timeout(TIMEOUT)
    yield driver
    # Captura pantalla si el test falló
    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        os.makedirs("screenshots", exist_ok=True)
        # Guarda evidencia del fallo para el artefacto de CI
        driver.save_screenshot(f"screenshots/{request.node.name}.png")
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Adjunta el resultado del test al item para screenshots on failure."""
    outcome = yield
    # Expone el reporte (setup/call/teardown) en el item
    setattr(item, "rep_" + outcome.get_result().when, outcome.get_result())
