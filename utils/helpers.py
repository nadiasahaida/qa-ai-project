"""Допоміжні функції для роботи з текстом сторінок."""
import re


def product_slug(name):
    """Перетворює назву товару на частину id кнопки на сайті.

    "Sauce Labs Backpack" -> "sauce-labs-backpack"
    """
    return name.lower().replace(" ", "-")


def parse_price(text):
    """Дістає число з тексту: "$29.99" -> 29.99, "Item total: $9" -> 9.0."""
    match = re.search(r"\d+(?:\.\d+)?", text)
    if match is None:
        raise ValueError(f"У тексті «{text}» немає числа")
    return float(match.group())
