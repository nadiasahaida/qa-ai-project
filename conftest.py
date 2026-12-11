"""Fixture Manager: керування драйвером та об'єктами сторінок."""
import os

import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import HEADLESS, PASSWORD, STANDARD_USER


def _build_options():
    """Параметри Chrome: headless для Docker/Jenkins, без вікон пароля."""
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    chrome_bin = os.getenv("CHROME_BIN")
    if chrome_bin:
        options.binary_location = chrome_bin
    return options


def _build_service():
    """Драйвер із CHROMEDRIVER_PATH (Docker) або через webdriver-manager."""
    driver_path = os.getenv("CHROMEDRIVER_PATH")
    if driver_path:
        return Service(driver_path)
    from webdriver_manager.chrome import ChromeDriverManager
    return Service(ChromeDriverManager().install())


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Зберігає результат кожної фази тесту, щоб знати про падіння."""
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture
def driver(request):
    """Створює браузер перед тестом і завжди закриває його після."""
    browser = webdriver.Chrome(service=_build_service(),
                               options=_build_options())
    if not HEADLESS:
        browser.maximize_window()
    yield browser
    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        allure.attach(browser.get_screenshot_as_png(),
                      name="Скриншот у момент падіння тесту",
                      attachment_type=allure.attachment_type.PNG)
    browser.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture
def inventory_page(driver):
    return InventoryPage(driver)


@pytest.fixture
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture
def checkout_page(driver):
    return CheckoutPage(driver)


@pytest.fixture
def logged_in(login_page, inventory_page):
    """Виконує вхід успішним користувачем і повертає каталог товарів."""
    login_page.open()
    login_page.login(STANDARD_USER, PASSWORD)
    assert inventory_page.get_title() == "Products"
    return inventory_page
