# QA AI Project — контекст репозиторію для ШІ-агента

Репозиторій автоматизованого тестування Swag Labs (UI) та REST API
(JSONPlaceholder) із вбудованою ШІ-системою (правила, скіли, команди,
хуки, субагенти). Мова коментарів, назв кроків Allure і документації — **українська**.

## Стек
Python 3.10+, Selenium 4, Pytest, Allure (allure-pytest), requests, flake8,
Docker, GitHub Actions. Усі залежності — у `requirements.txt`.

## Структура
```
pages/        Page Object класи (BasePage + сторінки Swag Labs)
tests/        UI-тести (test_*.py) та tests/api/ — API-тести
features/     BDD-сценарії Gherkin (.feature)
utils/        config, генератор даних, helpers
tools/        mock_api.py — локальний мок API для офлайн-запуску
conftest.py   fixture-и драйвера та Page Objects
reports/      Allure-результати (у .gitignore)
.claude/      settings.json, rules/, skills/, commands/, agents/, hooks/
```

## Команди
| Дія | Команда |
|---|---|
| Встановити залежності | `pip install -r requirements.txt` |
| Усі тести | `pytest` |
| UI-тести | `pytest tests --ignore=tests/api` |
| API-тести | `pytest tests/api` |
| Allure-звіт | `allure serve reports/allure-results` |
| Лінтер | `flake8 .` |
| Docker | `docker build -t qa-ai . && docker run --rm qa-ai` |

Змінні середовища: `BASE_URL`, `API_BASE_URL`, `HEADLESS=1`, `TIMEOUT`,
`CHROME_BIN`, `CHROMEDRIVER_PATH`, `API_TOKEN` (лише з env).

## Глобальні обмеження
1. Не використовувати `time.sleep()` — лише `WebDriverWait`/явні очікування.
2. Тести не містять локаторів: вони живуть в атрибутах Page Object.
3. Жодних секретів, токенів і паролів у коді — лише `os.getenv`.
   (Публічні демо-дані Swag Labs у `utils/config.py` — виняток.)
4. Кожен тест незалежний, не покладається на порядок виконання.
5. Код відповідає PEP8 (рядок ≤ 79 символів), `flake8 .` без зауважень.
6. Кроки Allure (`@allure.step`) і назви тестів — зрозумілою українською.
7. Завдання вважається виконаним лише після успішного `pytest` змінених тестів.

## Правила та інструменти ШІ
- Правила за типами файлів: `.claude/rules/*.md` (UI, API, звітність).
- Скіли: `test-design`, `failure-triage`, `bdd-gherkin`.
- Команди: `/gen-test`, `/review-qa`, `/analyze-fail`.
- Субагенти: `qa-reviewer` (лише читання), `test-writer` (запис + pytest).
- Хуки: `block_secrets.py` (PreToolUse), `lint_and_check.py` (PostToolUse),
  `run_affected_tests.sh` (Stop). Налаштовані в `.claude/settings.json`.
