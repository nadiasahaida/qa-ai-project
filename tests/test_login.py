"""Сценарії входу в систему."""
import allure

from utils.config import LOCKED_USER, PASSWORD, STANDARD_USER


@allure.feature("Авторизація")
@allure.story("Успішний вхід")
@allure.title("Успішний вхід зі стандартним користувачем")
@allure.severity(allure.severity_level.BLOCKER)
def test_successful_login(login_page, inventory_page):
    with allure.step("Крок 1. Вхід із коректними даними"):
        login_page.open()
        login_page.login(STANDARD_USER, PASSWORD)

    with allure.step("Крок 2. Відкрито каталог товарів"):
        assert inventory_page.get_title() == "Products"


@allure.feature("Авторизація")
@allure.story("Негативні сценарії")
@allure.title("Вхід із невірним паролем неможливий")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_with_wrong_password(login_page):
    with allure.step("Крок 1. Вхід із невірним паролем"):
        login_page.open()
        login_page.login(STANDARD_USER, "wrong_password")

    with allure.step("Крок 2. Показано повідомлення про помилку"):
        assert ("Username and password do not match"
                in login_page.get_error_message())


@allure.feature("Авторизація")
@allure.story("Негативні сценарії")
@allure.title("Заблокований користувач не може увійти")
@allure.severity(allure.severity_level.NORMAL)
def test_login_locked_out_user(login_page):
    with allure.step("Крок 1. Вхід заблокованим користувачем"):
        login_page.open()
        login_page.login(LOCKED_USER, PASSWORD)

    with allure.step("Крок 2. Показано повідомлення про блокування"):
        assert "locked out" in login_page.get_error_message()


@allure.feature("Авторизація")
@allure.story("Негативні сценарії")
@allure.title("Вхід із порожнім логіном показує вимогу ввести логін")
@allure.severity(allure.severity_level.MINOR)
def test_login_with_empty_username(login_page):
    with allure.step("Крок 1. Спроба входу без логіна"):
        login_page.open()
        login_page.enter_password(PASSWORD)
        login_page.click_login_button()

    with allure.step("Крок 2. Показано повідомлення про обов'язкове поле"):
        assert "Username is required" in login_page.get_error_message()
