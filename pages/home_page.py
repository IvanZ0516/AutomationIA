from selenium.webdriver.common.by import By

from pages.header_component import HeaderComponent


class HomePage(HeaderComponent):
    """Catálogo: listado de artículos y apertura de detalle."""

    PRODUCT_CARDS = (By.CSS_SELECTOR, "a[data-test^='product-']")
    CARD_PRODUCT_NAME = (By.CSS_SELECTOR, "[data-test='product-name']")

    def open_home(self):
        """Carga la home del Toolshop."""
        # Navega a la raíz del catálogo
        return self.open("/")

    def first_product_name(self) -> str:
        """Nombre del primer artículo visible en el catálogo."""
        # Espera a que exista al menos una tarjeta de producto
        card = self.wait_visible(self.PRODUCT_CARDS)
        # Lee el nombre mostrado en esa tarjeta
        return card.find_element(*self.CARD_PRODUCT_NAME).text.strip()

    def open_any_product(self):
        """Abre el detalle del primer artículo visible en la pantalla principal."""
        from pages.product_page import ProductPage

        # Espera a que un artículo del listado sea clickeable
        card = self.wait_clickable(self.PRODUCT_CARDS)
        # Guarda el nombre del artículo que se va a abrir
        self.opened_product_name = card.find_element(*self.CARD_PRODUCT_NAME).text.strip()
        # Clic en cualquier artículo del catálogo (el primero visible)
        card.click()
        product = ProductPage(self.driver)
        # Espera la navegación a la URL de detalle
        product.wait_url_contains("/product/")
        return product
