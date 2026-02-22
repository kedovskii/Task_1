import pytest
from praktikum.bun import Bun
from tests.bun_test_data import BUN_CASES_COMMON, BUN_CASES_PRICE, BUN_PRICE_VARIATIONS


class TestBun:
    """Тесты для класса Bun"""

    # 1. Тест инициализации булочки с разными параметрами
    @pytest.mark.parametrize("name,price", BUN_CASES_COMMON)
    def test_bun_initialization(self, name, price):
        bun = Bun(name, price)
        assert bun.name == name
        assert bun.price == price

    # 2. Тест получения названия булочки
    @pytest.mark.parametrize("name,price", BUN_CASES_COMMON)
    def test_get_name(self, name, price):
        bun = Bun(name, price)
        result = bun.get_name()
        assert result == name
        assert isinstance(result, str)

    # 3. Тест получения цены булочки
    @pytest.mark.parametrize("name,price", BUN_CASES_PRICE)
    def test_get_price(self, name, price):
        bun = Bun(name, price)
        result = bun.get_price()
        assert result == price
        assert isinstance(result, (int, float))

    # 4. Тест булочки с разными ценами
    @pytest.mark.parametrize("price", BUN_PRICE_VARIATIONS)
    def test_bun_price_variations(self, price):
        bun = Bun("test bun", price)
        assert bun.get_price() == price
