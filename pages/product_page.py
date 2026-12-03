from selenium.webdriver.common.by import By

from pages.header_component import HeaderComponent


class ProductPage(HeaderComponent):
    """Detalle de un artículo seleccionado desde el catálogo."""

    NAME = (By.CSS_SELECTOR, "[data-test='product-name']")
    UNIT_PRICE = (By.CSS_SELECTOR, "[data-test='unit-price']")
    DESCRIPTION = (By.CSS_SELECTOR, "[data-test='product-description']")
    ADD_TO_CART = (By.CSS_SELECTOR, "[data-test='add-to-cart']")

    def product_name(self) -> str:
        """Nombre visible en la pantalla de detalle."""
        # Espera el título del artículo en el detalle
        return self.get_text(self.NAME)

    def unit_price(self) -> str:
        """Precio unitario mostrado en el detalle."""
        # Lee el precio del artículo
        return self.get_text(self.UNIT_PRICE)

    def is_detail_loaded(self) -> bool:
        """True si el detalle muestra nombre y precio del artículo."""
        # Confirma que los bloques principales del detalle están visibles
        return self.is_visible(self.NAME) and self.is_visible(self.UNIT_PRICE)
