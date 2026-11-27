from selenium.webdriver.common.by import By

from pages.header_component import HeaderComponent


class LoginPage(HeaderComponent):
    """Formulario de autenticación."""

    EMAIL = (By.CSS_SELECTOR, "[data-test='email']")
    PASSWORD = (By.CSS_SELECTOR, "[data-test='password']")
    SUBMIT = (By.CSS_SELECTOR, "[data-test='login-submit']")

    def open_login(self):
        """Abre /auth/login."""
        # Navega a la pantalla de inicio de sesión
        return self.open("/auth/login")

    def login(self, email: str, password: str):
        """Inicia sesión con las credenciales dadas.

        Completa el formulario y espera la redirección a la cuenta.
        """
        from pages.account_page import AccountPage

        # Completa el email
        self.type(self.EMAIL, email)
        # Completa la contraseña
        self.type(self.PASSWORD, password)
        # Envía el formulario
        self.click(self.SUBMIT)
        # Espera la redirección a Mi cuenta
        account = AccountPage(self.driver)
        account.wait_url_contains("/account")
        return account
