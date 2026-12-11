"""API-тести ресурсу /users та роботи з токеном через середовище."""
import allure
import pytest

from utils.config import API_TOKEN


@allure.feature("API: користувачі")
@allure.story("Читання")
@allure.title("Користувач №{user_id} має коректний email")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("user_id", [1, 5, 10])
def test_get_user_has_valid_email(api, user_id):
    with allure.step(f"Крок 1. GET /users/{user_id}"):
        response = api.get(f"/users/{user_id}")

    with allure.step("Крок 2. Статус 200 та email містить @"):
        assert response.status_code == 200
        assert "@" in response.json()["email"]


@allure.feature("API: користувачі")
@allure.story("Авторизація")
@allure.title("Захищений запит використовує токен лише зі змінної середовища")
@allure.severity(allure.severity_level.MINOR)
def test_request_with_token_from_environment(api):
    if not API_TOKEN:
        pytest.skip("API_TOKEN не задано у середовищі")

    with allure.step("Крок 1. GET /users із заголовком Authorization"):
        response = api.get("/users",
                           headers={"Authorization": f"Bearer {API_TOKEN}"})

    with allure.step("Крок 2. Статус 200"):
        assert response.status_code == 200
