import pytest
from praktikum.ingredient import Ingredient
from tests.ingredient_test_data import (
    INGREDIENT_BASIC_CASES,
    INGREDIENT_INIT_CASES,
)


class TestIngredient:
    """Тесты для класса Ingredient"""

    # 1. Тест инициализации ингредиента с разными параметрами
    @pytest.mark.parametrize("ingredient_type,name,price", INGREDIENT_INIT_CASES)
    def test_ingredient_initialization(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.type == ingredient_type
        assert ingredient.name == name
        assert ingredient.price == price

    # 2. Тест получения названия ингредиента
    @pytest.mark.parametrize("ingredient_type,name,price", INGREDIENT_BASIC_CASES)
    def test_get_name(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        result = ingredient.get_name()
        assert result == name
        assert isinstance(result, str)

    # 3. Тест получения типа ингредиента
    @pytest.mark.parametrize("ingredient_type,name,price", INGREDIENT_BASIC_CASES)
    def test_get_type(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        result = ingredient.get_type()
        assert result == ingredient_type
        assert isinstance(result, str)

    # 4. Тест получения цены ингредиента
    @pytest.mark.parametrize("ingredient_type,name,price", INGREDIENT_BASIC_CASES)
    def test_get_price(self, ingredient_type, name, price):
        ingredient = Ingredient(ingredient_type, name, price)
        result = ingredient.get_price()
        assert result == price
        assert isinstance(result, (int, float))
