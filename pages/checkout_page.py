"""Сторінки оформлення замовлення (дані, огляд, підтвердження)."""
import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.helpers import parse_price


class CheckoutPage(BasePage):
    """Заповнення форми доставки, підтвердження та фінальне повідомлення."""

    URL = "/checkout-step-one.html"

    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    @allure.step("Користувач заповнює форму доставки: {first_name} "
                 "{last_name}, індекс {postal_code}")
    def fill_shipping_form(self, first_name, last_name, postal_code):
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    @allure.step("Користувач натискає кнопку «Continue»")
    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    @allure.step("Користувач натискає кнопку «Finish»")
    def click_finish(self):
        self.wait_for_url_contains("checkout-step-two")
        self.click(self.FINISH_BUTTON)

    @allure.step("Отримання цін товарів на сторінці огляду замовлення")
    def get_overview_prices(self):
        self.wait_for_url_contains("checkout-step-two")
        return [parse_price(text) for text in self.get_texts(self.ITEM_PRICES)]

    @allure.step("Отримання суми товарів («Item total») з огляду замовлення")
    def get_item_total(self):
        self.wait_for_url_contains("checkout-step-two")
        return parse_price(self.get_text(self.SUBTOTAL_LABEL))

    @allure.step("Система показує фінальне повідомлення про замовлення")
    def get_confirmation_message(self):
        self.wait_for_url_contains("checkout-complete")
        return self.get_text(self.COMPLETE_HEADER)

    @allure.step("Система показує повідомлення про помилку форми")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
