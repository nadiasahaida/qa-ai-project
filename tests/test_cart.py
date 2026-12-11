"""Сценарії роботи з кошиком."""
import allure

PRODUCT = "Sauce Labs Backpack"


@allure.feature("Кошик")
@allure.story("Додавання товару")
@allure.title("Доданий товар відображається в кошику та на значку кошика")
@allure.severity(allure.severity_level.CRITICAL)
def test_add_product_to_cart(logged_in, cart_page):
    with allure.step(f"Крок 1. Додавання товару «{PRODUCT}»"):
        logged_in.add_product_to_cart(PRODUCT)

    with allure.step("Крок 2. Значок кошика показує 1 товар"):
        assert logged_in.get_cart_count() == 1

    with allure.step("Крок 3. Товар присутній у кошику"):
        logged_in.open_cart()
        assert cart_page.is_product_in_cart(PRODUCT)


@allure.feature("Кошик")
@allure.story("Видалення товару")
@allure.title("Товар можна видалити з кошика")
@allure.severity(allure.severity_level.NORMAL)
def test_remove_product_from_cart(logged_in, cart_page):
    with allure.step("Крок 1. Додавання товару та перехід до кошика"):
        logged_in.add_product_to_cart(PRODUCT)
        logged_in.open_cart()
        assert cart_page.is_product_in_cart(PRODUCT)

    with allure.step(f"Крок 2. Видалення товару «{PRODUCT}»"):
        cart_page.remove_product(PRODUCT)

    with allure.step("Крок 3. Кошик порожній"):
        assert not cart_page.is_product_in_cart(PRODUCT)
