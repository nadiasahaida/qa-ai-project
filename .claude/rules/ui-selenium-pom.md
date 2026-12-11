---
description: Правила для UI-тестів Selenium та Page Object
paths:
  - "tests/*.py"
  - "pages/**/*.py"
---

# UI-тести: Page Object Model

- Кожна сторінка — клас у `pages/`, що успадковує `BasePage`.
- Локатори — атрибути класу (`LOGIN_BUTTON = (By.ID, "login-button")`).
  Тести **не містять** локаторів і викликів `driver.find_element`.
- Пріоритет локаторів: `By.ID` / `data-test` → CSS-селектор → XPath
  (XPath лише коли CSS не вистачає, без абсолютних шляхів `/html/body/...`).
- **Заборонено** `time.sleep()`. Використовуй `WebDriverWait` і
  `expected_conditions` через методи `BasePage` (`find`, `click`, `get_text`).
- Дія на сторінці = метод Page Object із `@allure.step` українською.
- Дані покупця — через `utils.data_generator`, не хардкод.
- Перевірки (`assert`) — у тесті, не у Page Object.
