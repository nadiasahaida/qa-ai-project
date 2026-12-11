"""Генерація випадкових тестових даних."""
import random
import string


def random_string(length=8):
    """Повертає випадковий рядок із малих латинських літер."""
    return "".join(random.choices(string.ascii_lowercase, k=length))


def generate_email(domain="example.com"):
    """Повертає випадкову електронну адресу, наприклад user_abcd@..."""
    return f"user_{random_string()}@{domain}"


def generate_postal_code():
    """Повертає випадковий п'ятицифровий поштовий індекс."""
    return "".join(random.choices(string.digits, k=5))


def generate_customer():
    """Повертає словник із випадковими даними покупця."""
    return {
        "first_name": random_string(6).capitalize(),
        "last_name": random_string(8).capitalize(),
        "postal_code": generate_postal_code(),
        "email": generate_email(),
    }
