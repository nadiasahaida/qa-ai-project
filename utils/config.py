"""Налаштування фреймворку: адреса сайту, облікові записи, таймаути."""
import os

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
TIMEOUT = int(os.getenv("TIMEOUT", "10"))
HEADLESS = os.getenv("HEADLESS", "0") == "1"

# Публічні демо-облікові записи сайту Swag Labs
STANDARD_USER = "standard_user"
LOCKED_USER = "locked_out_user"
PASSWORD = "secret_sauce"

# API-тести (за замовчуванням публічний JSONPlaceholder)
API_BASE_URL = os.getenv("API_BASE_URL",
                         "https://jsonplaceholder.typicode.com")
API_TOKEN = os.getenv("API_TOKEN")  # токен — лише зі змінної середовища
