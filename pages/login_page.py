"""Сторінка входу в систему."""
import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Введення логіна та пароля, натискання кнопки «Увійти»."""

    URL = "/"

    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test='error']")

    @allure.step("Користувач відкриває сторінку входу")
    def open(self):
        super().open()

    @allure.step("Користувач вводить логін «{username}»")
    def enter_username(self, username):
        self.type_text(self.USERNAME_INPUT, username)

    @allure.step("Користувач вводить пароль")
    def enter_password(self, password):
        self.type_text(self.PASSWORD_INPUT, password)

    @allure.step("Користувач натискає кнопку «Увійти»")
    def click_login_button(self):
        self.click(self.LOGIN_BUTTON)

    @allure.step("Користувач входить в систему як «{username}»")
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    @allure.step("Система показує повідомлення про помилку входу")
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
