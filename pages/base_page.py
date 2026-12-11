"""Базовий клас сторінки з обгортками над методами Selenium."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from utils.config import BASE_URL, TIMEOUT


class BasePage:
    """Спільна логіка всіх сторінок: явні очікування, пошук, кліки."""

    URL = "/"

    def __init__(self, driver, timeout=TIMEOUT):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        """Відкриває вказану адресу."""
        self.driver.get(url)

    def open(self):
        """Відкриває сторінку за адресою BASE_URL + URL класу."""
        self.open_url(BASE_URL + self.URL)

    def find(self, locator):
        """Шукає елемент, чекаючи його видимості (Explicit Wait)."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        """Повертає список елементів після повного завантаження сторінки."""
        self.wait.until(
            lambda d: d.execute_script("return document.readyState")
            == "complete")
        return self.driver.find_elements(*locator)

    def click(self, locator):
        """Клікає по елементу, дочекавшись його клікабельності."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator, text):
        """Очищає поле та вводить текст."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Повертає видимий текст елемента."""
        return self.find(locator).text

    def get_texts(self, locator):
        """Повертає тексти всіх елементів за локатором."""
        return [element.text for element in self.find_all(locator)]

    def select_by_value(self, locator, value):
        """Обирає пункт випадного списку за значенням."""
        Select(self.find(locator)).select_by_value(value)

    def is_visible(self, locator, timeout=3):
        """Повертає True, якщо елемент став видимим за вказаний час."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_until_invisible(self, locator):
        """Чекає, поки елемент зникне зі сторінки."""
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def wait_for_url_contains(self, part):
        """Чекає, поки адреса сторінки міститиме вказаний фрагмент."""
        return self.wait.until(EC.url_contains(part))
