---
description: Правила для Allure, фікстур pytest та логування
paths:
  - "tests/**/*.py"
  - "conftest.py"
  - "utils/**/*.py"
---

# Allure, fixture-и pytest, логування

- Кожен тест має `@allure.feature`, `@allure.story`, `@allure.title`
  (зрозуміла українська назва) і `@allure.severity`.
- Дії Page Object — `@allure.step("Користувач ...")`; логічні блоки тесту —
  `with allure.step("Крок N. ...")`.
- Вкладення (`allure.attach`) для даних запиту/відповіді та скриншота при падінні.
- Fixture-и — у `conftest.py`; драйвер: `yield` + `quit()` у teardown;
  scope за замовчуванням `function`, щоб тести були незалежні.
- Логування — модуль `logging`, не `print`. Рівні: `DEBUG` — деталі,
  `INFO` — ключові дії, `WARNING` — підозріле, `ERROR` — збій.
- Назви тестів: `test_<що_перевіряємо>_<умова>` англійською у snake_case,
  заголовок Allure — українською.
