from pages.home_page import HomePage


def test_open_any_product_from_home(driver):
    """Valida que un artículo de la home abre su pantalla de detalle."""
    # Arrange: abre el catálogo principal
    home = HomePage(driver).open_home()

    # Act: clic en cualquier artículo visible y navega al detalle
    product = home.open_any_product()

    # Assert: URL de producto y el mismo nombre que en el catálogo
    assert "/product/" in product.current_url()
    assert product.is_detail_loaded()
    assert product.product_name() == home.opened_product_name
    assert product.unit_price()
