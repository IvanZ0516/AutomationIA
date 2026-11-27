from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HeaderComponent(BasePage):
    """Navegación global de Toolshop."""

    HOME = (By.CSS_SELECTOR, "[data-test='nav-home']")
    CATEGORIES = (By.CSS_SELECTOR, "[data-test='nav-categories']")
    CONTACT = (By.CSS_SELECTOR, "[data-test='nav-contact']")
    SIGN_IN = (By.CSS_SELECTOR, "[data-test='nav-sign-in']")
    NAV_MENU = (By.CSS_SELECTOR, "[data-test='nav-menu']")
    SIGN_OUT = (By.CSS_SELECTOR, "[data-test='nav-sign-out']")
    CART = (By.CSS_SELECTOR, "[data-test='nav-cart']")
    CART_QTY = (By.CSS_SELECTOR, "[data-test='cart-quantity']")

    def go_home(self):
        """Abre el catálogo (Inicio)."""
        # Clic en el menú Inicio
        self.click(self.HOME)
        return self

    def go_contact(self):
        """Abre la página de contacto."""
        # Clic en Contacto del header
        self.click(self.CONTACT)
        from pages.contact_page import ContactPage
        return ContactPage(self.driver)

    def go_sign_in(self):
        """Abre el formulario de login."""
        # Clic en Iniciar sesión
        self.click(self.SIGN_IN)
        from pages.login_page import LoginPage
        return LoginPage(self.driver)

    def go_cart(self):
        """Abre el checkout / carrito."""
        # Clic en el icono del carrito
        self.click(self.CART)
        from pages.checkout_page import CheckoutPage
        return CheckoutPage(self.driver)

    def cart_quantity(self) -> str:
        """Cantidad mostrada en el badge del carrito."""
        return self.get_text(self.CART_QTY)

    def is_logged_in(self) -> bool:
        """True si el menú de cuenta (sesión iniciada) es visible."""
        return self.is_visible(self.NAV_MENU)

    def user_menu_name(self) -> str:
        """Nombre mostrado en el menú de usuario autenticado."""
        return self.get_text(self.NAV_MENU)
