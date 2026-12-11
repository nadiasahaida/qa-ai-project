"""Сторінка кошика."""
import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.helpers import product_slug


class CartPage(BasePage):
    """Перевірка наявності товару в кошику та перехід до оформлення."""

    URL = "/cart.html"

    TITLE = (By.CLASS_NAME, "title")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    REMOVE_BUTTON_ID = "remove-{slug}"

    @allure.step("Отримання списку товарів у кошику")
    def get_item_names(self):
        self.find(self.TITLE)
        return self.get_texts(self.ITEM_NAMES)

    @allure.step("Перевірка наявності товару «{product_name}» у кошику")
    def is_product_in_cart(self, product_name):
        return product_name in self.get_item_names()

    @allure.step("Користувач видаляє товар «{product_name}» з кошика")
    def remove_product(self, product_name):
        slug = product_slug(product_name)
        locator = (By.ID, self.REMOVE_BUTTON_ID.format(slug=slug))
        self.click(locator)
        self.wait_until_invisible(locator)

    @allure.step("Користувач натискає кнопку «Checkout»")
    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
        self.wait_for_url_contains("checkout-step-one")

    @allure.step("Користувач натискає «Continue Shopping»")
    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)
        self.wait_for_url_contains("inventory.html")
