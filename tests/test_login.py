from pages.login_page import LoginPage
from testdata.users import CUSTOMER_EMAIL, CUSTOMER_PASSWORD


def test_login_customer(driver):
    """Valida el inicio de sesión con el usuario customer de Toolshop."""
    # Arrange: abre la pantalla de login
    login_page = LoginPage(driver).open_login()

    # Act: autentica con las credenciales del customer
    account = login_page.login(CUSTOMER_EMAIL, CUSTOMER_PASSWORD)

    # Assert: llega a /account y el header muestra la sesión
    assert "/account" in account.current_url()
    assert account.is_logged_in()
    assert "Jane Doe" in account.user_menu_name()
    assert account.page_title()
