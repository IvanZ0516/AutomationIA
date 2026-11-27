from selenium.webdriver.common.by import By

from pages.header_component import HeaderComponent


class AccountPage(HeaderComponent):
    """Área de cuenta del usuario autenticado."""

    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='page-title']")
    FAVORITES = (By.CSS_SELECTOR, "[data-test='nav-favorites']")
    PROFILE = (By.CSS_SELECTOR, "[data-test='nav-profile']")
    INVOICES = (By.CSS_SELECTOR, "[data-test='nav-invoices']")
    MESSAGES = (By.CSS_SELECTOR, "[data-test='nav-messages']")

    def page_title(self) -> str:
        """Título visible de la página de cuenta."""
        # Lee el encabezado data-test page-title
        return self.get_text(self.PAGE_TITLE)
