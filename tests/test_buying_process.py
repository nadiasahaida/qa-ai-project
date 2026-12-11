"""Наскрізні сценарії покупки товару."""
import allure

from utils.config import PASSWORD, STANDARD_USER
from utils.data_generator import generate_customer

PRODUCT = "Sauce Labs Backpack"
SECOND_PRODUCT = "Sauce Labs Bike Light"
CONFIRMATION = "Thank you for your order!"


@allure.feature("Покупка товару")
@allure.story("Наскрізний сценарій покупки")
@allure.title("Повний цикл покупки: від входу до підтвердження замовлення")
@allure.severity(allure.severity_level.CRITICAL)
def test_full_purchase_flow(login_page, inventory_page, cart_page,
                            checkout_page):
    customer = generate_customer()
    allure.attach(
        "\n".join(f"{key}: {value}" for key, value in customer.items()),
        name="Згенеровані дані покупця",
        attachment_type=allure.attachment_type.TEXT)

    with allure.step("Крок 1. Вхід успішним користувачем"):
        login_page.open()
        login_page.login(STANDARD_USER, PASSWORD)
        assert inventory_page.get_title() == "Products"

    with allure.step(f"Крок 2. Додавання товару «{PRODUCT}» до кошика"):
        inventory_page.add_product_to_cart(PRODUCT)
        inventory_page.open_cart()

    with allure.step("Крок 3. Перевірка наявності товару в кошику"):
        assert cart_page.is_product_in_cart(PRODUCT)

    with allure.step("Крок 4. Перехід до оформлення замовлення"):
        cart_page.click_checkout()

    with allure.step("Крок 5. Заповнення форми доставки"):
        checkout_page.fill_shipping_form(customer["first_name"],
                                         customer["last_name"],
                                         customer["postal_code"])
        checkout_page.click_continue()

    with allure.step("Крок 6. Підтвердження замовлення та перевірка"):
        checkout_page.click_finish()
        assert checkout_page.get_confirmation_message() == CONFIRMATION


@allure.feature("Покупка товару")
@allure.story("Оформлення кількох товарів")
@allure.title("Сума замовлення дорівнює сумі цін обраних товарів")
@allure.severity(allure.severity_level.NORMAL)
def test_order_total_matches_item_prices(logged_in, cart_page,
                                         checkout_page):
    customer = generate_customer()

    with allure.step("Крок 1. Додавання двох товарів до кошика"):
        logged_in.add_product_to_cart(PRODUCT)
        logged_in.add_product_to_cart(SECOND_PRODUCT)
        logged_in.open_cart()

    with allure.step("Крок 2. Перехід до форми доставки"):
        cart_page.click_checkout()
        checkout_page.fill_shipping_form(customer["first_name"],
                                         customer["last_name"],
                                         customer["postal_code"])
        checkout_page.click_continue()

    with allure.step("Крок 3. Порівняння суми замовлення з цінами товарів"):
        prices = checkout_page.get_overview_prices()
        assert len(prices) == 2
        assert round(sum(prices), 2) == checkout_page.get_item_total()
