"""Сценарії сортування товарів у каталозі."""
import allure


@allure.feature("Каталог товарів")
@allure.story("Сортування")
@allure.title("Сортування товарів за ціною від меншої до більшої")
@allure.severity(allure.severity_level.NORMAL)
def test_sort_by_price_low_to_high(logged_in):
    with allure.step("Крок 1. Вибір сортування за зростанням ціни"):
        logged_in.sort_by(logged_in.SORT_PRICE_ASC)

    with allure.step("Крок 2. Ціни розташовані за зростанням"):
        prices = logged_in.get_product_prices()
        assert prices == sorted(prices)


@allure.feature("Каталог товарів")
@allure.story("Сортування")
@allure.title("Сортування товарів за назвою від Z до A")
@allure.severity(allure.severity_level.MINOR)
def test_sort_by_name_z_to_a(logged_in):
    with allure.step("Крок 1. Вибір сортування за назвою Z-A"):
        logged_in.sort_by(logged_in.SORT_NAME_DESC)

    with allure.step("Крок 2. Назви розташовані у зворотному порядку"):
        names = logged_in.get_product_names()
        assert names == sorted(names, reverse=True)
