"""API-тести ресурсу /posts (створено командою /gen-test)."""
import allure
import pytest

from utils.data_generator import generate_email, random_string


@allure.feature("API: пости")
@allure.story("Читання")
@allure.title("Пост №{post_id} повертається зі статусом 200")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_get_post_returns_200(api, post_id):
    with allure.step(f"Крок 1. GET /posts/{post_id}"):
        response = api.get(f"/posts/{post_id}")

    with allure.step("Крок 2. Статус 200 та коректні поля"):
        assert response.status_code == 200
        body = response.json()
        assert body["id"] == post_id
        assert {"userId", "title", "body"} <= set(body)


@allure.feature("API: пости")
@allure.story("Негативні сценарії")
@allure.title("Неіснуючий пост {post_id} повертає 404")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("post_id", [0, 101, 99999])
def test_get_missing_post_returns_404(api, post_id):
    with allure.step(f"Крок 1. GET /posts/{post_id}"):
        response = api.get(f"/posts/{post_id}")

    with allure.step("Крок 2. Статус 404"):
        assert response.status_code == 404


@allure.feature("API: пости")
@allure.story("Створення")
@allure.title("Створення поста повертає 201 та переданий вміст")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_post_returns_201(api):
    payload = {"title": random_string(10), "body": generate_email(),
               "userId": 1}

    with allure.step("Крок 1. POST /posts зі згенерованими даними"):
        response = api.post("/posts", json=payload)

    with allure.step("Крок 2. Статус 201, поля збігаються, id присвоєно"):
        assert response.status_code == 201
        body = response.json()
        assert body["title"] == payload["title"]
        assert body["userId"] == 1
        assert isinstance(body["id"], int)


@allure.feature("API: пости")
@allure.story("Оновлення")
@allure.title("Повне оновлення поста повертає 200")
@allure.severity(allure.severity_level.NORMAL)
def test_update_post_returns_200(api):
    payload = {"id": 1, "title": "Оновлений", "body": "текст", "userId": 1}

    with allure.step("Крок 1. PUT /posts/1"):
        response = api.put("/posts/1", json=payload)

    with allure.step("Крок 2. Статус 200 та оновлений заголовок"):
        assert response.status_code == 200
        assert response.json()["title"] == "Оновлений"


@allure.feature("API: пости")
@allure.story("Список")
@allure.title("Список постів містить 100 елементів з обов'язковими полями")
@allure.severity(allure.severity_level.MINOR)
def test_list_posts_returns_100_items(api):
    with allure.step("Крок 1. GET /posts"):
        response = api.get("/posts")

    with allure.step("Крок 2. Статус 200 та 100 елементів"):
        assert response.status_code == 200
        posts = response.json()
        assert len(posts) == 100
        assert all("title" in post for post in posts)
