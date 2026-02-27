import pytest
from praktikum.bun import Bun
from test_data.bun_test_data import (
    BUN_NAME_CASES,
    BUN_PRICE_CASES,
    DEFAULT_BUN_NAME,
    DEFAULT_BUN_PRICE,
)


class TestBun:
    """Тесты для класса Bun"""

    # Тест метода get_name (меняется только name)
    @pytest.mark.parametrize("name", BUN_NAME_CASES)
    def test_get_name_returns_correct_name(self, name):
        """Проверяет, что get_name возвращает корректное имя"""
        bun = Bun(name, DEFAULT_BUN_PRICE)
        assert bun.get_name() == name

    def test_get_name_returns_string(self):
        """Проверяет, что get_name возвращает строку"""
        bun = Bun(DEFAULT_BUN_NAME, DEFAULT_BUN_PRICE)
        assert isinstance(bun.get_name(), str)

    # Тест метода get_price (меняется только price)
    @pytest.mark.parametrize("price", BUN_PRICE_CASES)
    def test_get_price_returns_correct_price(self, price):
        """Проверяет, что get_price возвращает корректную цену"""
        bun = Bun(DEFAULT_BUN_NAME, price)
        assert bun.get_price() == price

    def test_get_price_returns_number(self):
        """Проверяет, что get_price возвращает число"""
        bun = Bun(DEFAULT_BUN_NAME, DEFAULT_BUN_PRICE)
        assert isinstance(bun.get_price(), (int, float))
