from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from config.settings import BASE_URL, TIMEOUT


class BasePage:
    """Acciones comunes y esperas explícitas para todas las páginas."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    @staticmethod
    def data_test(value: str) -> str:
        """Devuelve el selector CSS de un atributo data-test."""
        return f"[data-test='{value}']"

    def open(self, path: str = "/"):
        """Navega a una ruta relativa de Toolshop."""
        # Abre la URL completa de la aplicación
        self.driver.get(f"{BASE_URL.rstrip('/')}{path}")
        return self

    def click(self, locator: tuple):
        """Espera a que el elemento sea clickeable y hace clic."""
        # Espera visibilidad interactiva antes del clic
        self.wait.until(EC.element_to_be_clickable(locator)).click()
        return self

    def type(self, locator: tuple, text: str, clear: bool = True):
        """Escribe texto en un campo."""
        # Localiza el input y escribe el valor
        el = self.wait.until(EC.visibility_of_element_located(locator))
        if clear:
            el.clear()
        el.send_keys(text)
        return self

    def get_text(self, locator: tuple) -> str:
        """Devuelve el texto visible del elemento."""
        # Espera a que el elemento exista en pantalla
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def is_visible(self, locator: tuple) -> bool:
        """True si el elemento es visible dentro del timeout."""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def wait_visible(self, locator: tuple):
        """Espera a que el locator sea visible y lo devuelve."""
        # Bloquea hasta visibilidad o timeout
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_clickable(self, locator: tuple):
        """Espera a que el locator sea clickeable y lo devuelve."""
        # Bloquea hasta que el elemento acepte clic
        return self.wait.until(EC.element_to_be_clickable(locator))

    def select_by_value(self, locator: tuple, value: str):
        """Selecciona una opción de un <select> por value."""
        # Espera el combo y elige el valor indicado
        el = self.wait.until(EC.element_to_be_clickable(locator))
        Select(el).select_by_value(value)
        return self

    def wait_url_contains(self, fragment: str):
        """Espera a que la URL actual incluya el fragmento indicado."""
        # Confirma la navegación por cambio de URL
        self.wait.until(EC.url_contains(fragment))
        return self

    def current_url(self) -> str:
        """URL actual del navegador."""
        return self.driver.current_url
