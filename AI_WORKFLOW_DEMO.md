# AI_WORKFLOW_DEMO — докази роботи ШІ-системи

Цей файл показує, що налаштована система (правила, скіли, команди, хуки,
субагенти) працює. Усі виводи хуків і pytest — **реальні**, отримані
запуском у цьому репозиторії.

## 1. Виклик кастомної команди `/gen-test`

**Виклик:**
```
/gen-test GET /posts/{id} та POST /posts на https://jsonplaceholder.typicode.com
```

**Що зробив агент за `.claude/commands/gen-test.md`:**
1. Визначив тип — API, прочитав `.claude/rules/api-requests.md`.
2. Застосував скіл `test-design`: еквівалентні класи id (існуючі 1–100 /
   неіснуючі 0, 101, 99999), граничні значення 0, 1, 100, 101.
3. Створив `tests/api/test_posts_api.py` (5 тестів, 9 запусків завдяки
   `@pytest.mark.parametrize`), fixture `api` — у `tests/api/conftest.py`.
4. Запустив `pytest` і `flake8` до зеленого результату.

**Результат:**
```
tests/api/test_posts_api.py .........
tests/api/test_users_api.py ...s            (s — тест токена, пропущений
                                              без змінної API_TOKEN, за правилом)
```
Аналогічно `/gen-test negative checkout form` створила
`tests/test_checkout_validation.py` (3 параметризовані UI-кейси через
Page Object, без локаторів у тесті).

Повний прогін усього репозиторію (UI + API + хуки):
```
34 passed, 1 skipped    (двічі поспіль, flake8 — без зауважень)
```

## 2. Спрацювання хуків

### 2.1 Захисний хук `block_secrets.py` (PreToolUse)
```
$ echo <JSON: Write tests/test_x.py з API_KEY> | python .claude/hooks/block_secrets.py
ЗАБЛОКОВАНО: у tests/test_x.py виявлено жорстко закодований секрет. Використовуй os.getenv(...) замість значення в коді.
[код виходу: 2]
$ echo <JSON: Bash "git push origin main --force"> | python .claude/hooks/block_secrets.py
ЗАБЛОКОВАНО: небезпечна команда (force-push): git push origin main --force
[код виходу: 2]
```

### 2.2 Хук якості `lint_and_check.py` (PostToolUse): time.sleep і помилки flake8
```
$ echo <JSON: Write tests/test_tmp_sleep.py> | python .claude/hooks/lint_and_check.py
Перевірка якості tests/test_tmp_sleep.py не пройдена:
 - time.sleep() заборонено — використай явне очікування (WebDriverWait)
 - flake8:
tests/test_tmp_sleep.py:6:5: F841 local variable 'x' is assigned to but never used
tests/test_tmp_sleep.py:6:6: E225 missing whitespace around operator
Виправ зауваження й збережи файл знову.
[код виходу: 2]
```

### 2.3 Хук верифікації `run_affected_tests.sh` (Stop)
Агент не може завершити задачу, поки новий/змінений тест падає:
```
$ echo {} | bash .claude/hooks/run_affected_tests.sh   # у репозиторії є новий падаючий тест
============================= test session starts ==============================
platform linux -- Python 3.13.18, pytest-9.1.1, pluggy-1.6.0
rootdir: /tmp/stoptest
configfile: pytest.ini
plugins: anyio-4.15.1, platformdirs-4.13.5, allure-pytest-2.16.2
collected 1 item

tests/test_new_broken.py F                                               [100%]

=================================== FAILURES ===================================
_________________________________ test_broken __________________________________

    def test_broken():
>       assert 1 == 2
E       assert 1 == 2

tests/test_new_broken.py:5: AssertionError
=========================== short test summary info ============================
FAILED tests/test_new_broken.py::test_broken - assert 1 == 2
============================== 1 failed in 0.02s ===============================
Верифікація не пройдена: виправ тести/сценарії й повтори.
[код виходу: 2]
$ echo {} | bash .claude/hooks/run_affected_tests.sh   # новий тест виправлено
============================= test session starts ==============================
platform linux -- Python 3.13.18, pytest-9.1.1, pluggy-1.6.0
rootdir: /tmp/stoptest
configfile: pytest.ini
plugins: anyio-4.15.1, platformdirs-4.13.5, allure-pytest-2.16.2
collected 1 item

tests/test_new_ok.py .                                                   [100%]

============================== 1 passed in 0.01s ===============================
[код виходу: 0]
```
Автоматичні перевірки самих хуків — `tests/test_ai_hooks.py` (входять у `pytest`).

## 3. Скіл `test-design` — приклад результату

**Вимога:** «Поле Postal Code на формі доставки обов'язкове, приймає 5–10
цифр. Замовлення оформлюється, лише якщо First Name, Last Name і Postal Code
заповнені».

**Еквівалентні класи**
| Поле | Валідний клас | Невалідні класи |
|---|---|---|
| Postal Code | 5–10 цифр | порожнє; < 5 цифр; > 10 цифр; літери/спецсимволи |
| First/Last Name | непорожній рядок | порожній рядок; лише пробіли |

**Граничні значення (Postal Code, довжина)**
| Межа | Значення | Очікування |
|---|---|---|
| min−1 | 4 цифри | помилка |
| min | 5 цифр | прийнято |
| min+1 | 6 цифр | прийнято |
| max−1 | 9 цифр | прийнято |
| max | 10 цифр | прийнято |
| max+1 | 11 цифр | помилка |

**Таблиця рішень**
| Умова / Правило | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| First Name заповнене | Т | Н | Т | Т |
| Last Name заповнене | Т | Т | Н | Т |
| Postal Code валідний | Т | Т | Т | Н |
| **Дія** | замовлення оформлено | помилка First Name | помилка Last Name | помилка Postal Code |

**Тест-кейси (фрагмент)**
| ID | Назва | Кроки | Очікуваний результат | Техніка | Пріоритет |
|---|---|---|---|---|---|
| TC-01 | Усі поля валідні | заповнити форму, Continue | перехід до огляду | EP | High |
| TC-02 | Порожній First Name | лишити поле порожнім | «First Name is required» | Таблиця рішень R2 | High |
| TC-03 | Postal Code 4 цифри | ввести 1234 | помилка | BVA | Medium |
| TC-04 | Postal Code 11 цифр | ввести 12345678901 | помилка | BVA | Medium |

TC-02 автоматизовано: `test_checkout_requires_all_fields` (параметризація
за R2–R4 без урахування довжини індексу — сайт-демо її не перевіряє, тож
TC-03/04 залишено як ручні).

## 4. Скіл `failure-triage` — аналіз падіння та баг-репорт

**Виклик:** `/analyze-fail` на логу нижче (прогін проти тестового середовища,
де ендпоінт поводиться некоректно).

```
============================= test session starts ==============================
platform linux -- Python 3.13.18, pytest-9.1.1, pluggy-1.6.0
rootdir: /home/claude/p2/qa-ai-project
configfile: pytest.ini
plugins: anyio-4.15.1, platformdirs-4.13.5, allure-pytest-2.16.2
collected 9 items
tests/api/test_posts_api.py ....F....                                    [100%]
=================================== FAILURES ===================================
____________________ test_get_missing_post_returns_404[101] ____________________
tests/api/test_posts_api.py:34: in test_get_missing_post_returns_404
    assert response.status_code == 404
E   assert 200 == 404
E    +  where 200 = <Response [200]>.status_code
=========================== short test summary info ============================
FAILED tests/api/test_posts_api.py::test_get_missing_post_returns_404[101] - ...
========================= 1 failed, 8 passed in 0.05s ==========================
```

**Висновок:** дефект продукту (впевненість: висока).

**Докази:**
- Тест перевіряє негативний сценарій; решта 8 перевірок (включно з валідними
  id) пройшли — автотест і середовище працездатні.
- Запит `GET /posts/101` повернув `200` замість `404` — відповідь не залежить
  від локаторів чи очікувань тесту, значення id 101 виходить за діапазон 1–100.
- Падіння детерміноване: одна параметризація, без таймаутів чи помилок з'єднання.

**Рекомендація:** виправити обробку неіснуючого id на сервері; тест залишити
без змін.

**Баг-репорт (Jira)**
- **Summary:** [API /posts] GET /posts/101 повертає 200 замість 404 для неіснуючого поста
- **Environment:** тестове середовище, API `/posts`, Python requests, pytest 9
- **Steps to Reproduce:**
  1. Надіслати `GET {API_BASE_URL}/posts/101` (існують лише id 1–100)
  2. Перевірити статус-код відповіді
- **Actual Result:** `200 OK`, тіло відповіді порожнє `{}`
- **Expected Result:** `404 Not Found`
- **Severity:** Major — некоректна обробка неіснуючого ресурсу вводить клієнтів
  в оману, але не блокує основні сценарії
- **Priority:** Medium
- **Attachments:** лог pytest вище, `reports/allure-results`

## 5. Команда `/review-qa` — приклад результату

**Виклик:** `/review-qa tests/test_legacy_cart.py` (суб-агент `qa-reviewer`,
лише читання). Приклад проблемного коду та вердикту:

```python
def test_cart(driver):
    driver.get("https://www.saucedemo.com")
    time.sleep(3)
    driver.find_element(By.XPATH, "/html/body/div/div/form/div[3]/input").click()
    password = "secret_sauce_prod_key_123"
```

| Файл:рядок | Антипатерн | Серйозність | Як виправити |
|---|---|---|---|
| test_legacy_cart.py:3 | `time.sleep(3)` | High | `WebDriverWait` через `BasePage` |
| test_legacy_cart.py:4 | абсолютний XPath + локатор у тесті | High | CSS/ID у класі Page Object |
| test_legacy_cart.py:5 | захардкоджений секрет | Critical | `os.getenv(...)` |
| test_legacy_cart.py:1–5 | немає жодного `assert` | High | додати перевірку вмісту кошика |
| test_legacy_cart.py | немає негативного сценарію та Allure-кроків | Medium | параметризація, `@allure.step` |

Вердикт: ❌ потребує змін.

## 6. Субагенти та інтеграції
- Субагенти: `qa-reviewer` (лише Read/Grep/Glob) і `test-writer`
  (Edit/Write, `pytest`, `flake8`) — `.claude/agents/`.
- MCP: `.mcp.json` — Playwright (інспекція DOM), SQLite, GitHub (токен
  береться зі змінної середовища, у файлі секретів немає).
- CI: `.github/workflows/qa.yml` (flake8, перевірка `.feature`, мок-API,
  `pytest`, артефакт Allure), а також `Dockerfile` і `Jenkinsfile`.
