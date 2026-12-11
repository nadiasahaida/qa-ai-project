"""Сторінка каталогу товарів."""
import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.helpers import parse_price, product_slug


class InventoryPage(BasePage):
    """Додавання товару в кошик, перехід до кошика, сортування."""

    URL = "/inventory.html"

    SORT_NAME_ASC = "az"
    SORT_NAME_DESC = "za"
    SORT_PRICE_ASC = "lohi"
    SORT_PRICE_DESC = "hilo"

    TITLE = (By.CLASS_NAME, "title")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    ADD_BUTTON_ID = "add-to-cart-{slug}"
    REMOVE_BUTTON_ID = "remove-{slug}"

    @allure.step("Отримання заголовка сторінки каталогу товарів")
    def get_title(self):
        return self.get_text(self.TITLE)

    @allure.step("Користувач додає товар «{product_name}» до кошика")
    def add_product_to_cart(self, product_name):
        slug = product_slug(product_name)
        self.click((By.ID, self.ADD_BUTTON_ID.format(slug=slug)))
        self.find((By.ID, self.REMOVE_BUTTON_ID.format(slug=slug)))

    @allure.step("Користувач видаляє товар «{product_name}» з каталогу")
    def remove_product(self, product_name):
        slug = product_slug(product_name)
        self.click((By.ID, self.REMOVE_BUTTON_ID.format(slug=slug)))
        self.find((By.ID, self.ADD_BUTTON_ID.format(slug=slug)))

    @allure.step("Користувач переходить до кошика")
    def open_cart(self):
        self.click(self.CART_LINK)
        self.wait_for_url_contains("cart.html")

    @allure.step("Користувач обирає сортування «{sort_value}»")
    def sort_by(self, sort_value):
        self.select_by_value(self.SORT_DROPDOWN, sort_value)

    @allure.step("Отримання списку назв товарів на сторінці")
    def get_product_names(self):
        return self.get_texts(self.ITEM_NAMES)

    @allure.step("Отримання списку цін товарів на сторінці")
    def get_product_prices(self):
        return [parse_price(text) for text in self.get_texts(self.ITEM_PRICES)]

    @allure.step("Отримання кількості товарів на значку кошика")
    def get_cart_count(self):
        if self.is_visible(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0
