import pytest
from praktikum.ingredient import Ingredient
from test_data.ingredient_test_data import (
    INGREDIENT_TYPE_CASES,
    INGREDIENT_NAME_CASES,
    INGREDIENT_PRICE_CASES,
    DEFAULT_INGREDIENT_TYPE,
    DEFAULT_INGREDIENT_NAME,
    DEFAULT_INGREDIENT_PRICE,
)


class TestIngredient:
    """Тесты для класса Ingredient"""

    # Тест метода get_name
    @pytest.mark.parametrize("name", INGREDIENT_NAME_CASES)
    def test_get_name_returns_correct_name(self, name):
        """Проверяет, что get_name возвращает корректное имя"""
        ingredient = Ingredient(DEFAULT_INGREDIENT_TYPE, name, DEFAULT_INGREDIENT_PRICE)
        assert ingredient.get_name() == name

    def test_get_name_returns_string(self):
        """Проверяет, что get_name возвращает строку"""
        ingredient = Ingredient(DEFAULT_INGREDIENT_TYPE, DEFAULT_INGREDIENT_NAME, DEFAULT_INGREDIENT_PRICE)
        assert isinstance(ingredient.get_name(), str)

    # Тест метода get_type
    @pytest.mark.parametrize("ingredient_type", INGREDIENT_TYPE_CASES)
    def test_get_type_returns_correct_type(self, ingredient_type):
        """Проверяет, что get_type возвращает корректный тип"""
        ingredient = Ingredient(ingredient_type, DEFAULT_INGREDIENT_NAME, DEFAULT_INGREDIENT_PRICE)
        assert ingredient.get_type() == ingredient_type

    def test_get_type_returns_string(self):
        """Проверяет, что get_type возвращает строку"""
        ingredient = Ingredient(DEFAULT_INGREDIENT_TYPE, DEFAULT_INGREDIENT_NAME, DEFAULT_INGREDIENT_PRICE)
        assert isinstance(ingredient.get_type(), str)

    # Тест метода get_price
    @pytest.mark.parametrize("price", INGREDIENT_PRICE_CASES)
    def test_get_price_returns_correct_price(self, price):
        """Проверяет, что get_price возвращает корректную цену"""
        ingredient = Ingredient(DEFAULT_INGREDIENT_TYPE, DEFAULT_INGREDIENT_NAME, price)
        assert ingredient.get_price() == price

    def test_get_price_returns_number(self):
        """Проверяет, что get_price возвращает число"""
        ingredient = Ingredient(DEFAULT_INGREDIENT_TYPE, DEFAULT_INGREDIENT_NAME, DEFAULT_INGREDIENT_PRICE)
        assert isinstance(ingredient.get_price(), (int, float))
