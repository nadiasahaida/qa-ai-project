"""Негативні сценарії форми доставки (створено командою /gen-test)."""
import allure
import pytest

from utils.data_generator import generate_customer

PRODUCT = "Sauce Labs Backpack"


@allure.feature("Покупка товару")
@allure.story("Валідація форми доставки")
@allure.title("Порожнє поле «{missing}» блокує оформлення замовлення")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("missing, message", [
    ("first_name", "First Name is required"),
    ("last_name", "Last Name is required"),
    ("postal_code", "Postal Code is required"),
])
def test_checkout_requires_all_fields(logged_in, cart_page, checkout_page,
                                      missing, message):
    customer = generate_customer()
    customer[missing] = ""

    with allure.step("Крок 1. Додавання товару та перехід до оформлення"):
        logged_in.add_product_to_cart(PRODUCT)
        logged_in.open_cart()
        cart_page.click_checkout()

    with allure.step(f"Крок 2. Форма без поля «{missing}»"):
        checkout_page.fill_shipping_form(customer["first_name"],
                                         customer["last_name"],
                                         customer["postal_code"])
        checkout_page.click_continue()

    with allure.step("Крок 3. Показано повідомлення про обов'язкове поле"):
        assert message in checkout_page.get_error_message()
