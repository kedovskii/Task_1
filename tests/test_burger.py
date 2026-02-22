import pytest
from unittest.mock import Mock

from praktikum.bun import Bun
from praktikum.burger import Burger
from tests.burger_test_data import (
    ADD_INGREDIENT_COUNTS,
    MOVE_INGREDIENT_CASES,
    REMOVE_INGREDIENT_COUNTS,
    SET_BUNS_DATA,
)


class TestBurger:
    """
    Тесты для класса Burger.

    Scope: покрываем happy path.
    Негативные кейсы с невалидными индексами для remove/move
    не включены, так как отдельная обработка таких ситуаций
    в реализации отсутствует.
    """

    # 1. Тест инициализации бургера
    def test_burger_initialization(self, burger):
        assert burger.bun is None
        assert burger.ingredients == []

    # 2. Тест установки булочки
    @pytest.mark.parametrize("name,price", SET_BUNS_DATA)
    def test_set_buns(self, burger, name, price):
        bun = Bun(name, price)
        burger.set_buns(bun)
        assert burger.bun == bun

    # 3. Тест добавления ингредиентов
    @pytest.mark.parametrize("ingredient_count", ADD_INGREDIENT_COUNTS)
    def test_add_ingredient(self, burger_with_bun, ingredients_pack, ingredient_count):
        expected_ingredients = ingredients_pack[:ingredient_count]

        for ingredient in expected_ingredients:
            burger_with_bun.add_ingredient(ingredient)

        assert burger_with_bun.ingredients == expected_ingredients

    # 4. Тест удаления ингредиента
    @pytest.mark.parametrize("ingredient_count", REMOVE_INGREDIENT_COUNTS)
    def test_remove_ingredient(self, burger_with_bun, ingredients_pack, ingredient_count):
        current_ingredients = ingredients_pack[:ingredient_count]
        for ingredient in current_ingredients:
            burger_with_bun.add_ingredient(ingredient)

        burger_with_bun.remove_ingredient(1)

        expected_ingredients = current_ingredients[:]
        del expected_ingredients[1]
        assert burger_with_bun.ingredients == expected_ingredients

    # 5. Тест перемещения ингредиента
    @pytest.mark.parametrize("ingredient_count,from_index,to_index", MOVE_INGREDIENT_CASES)
    def test_move_ingredient(self, burger_with_bun, ingredients_pack, ingredient_count, from_index, to_index):
        current_ingredients = ingredients_pack[:ingredient_count]
        for ingredient in current_ingredients:
            burger_with_bun.add_ingredient(ingredient)

        moved_ingredient = current_ingredients[from_index]
        burger_with_bun.move_ingredient(from_index, to_index)

        expected_ingredients = current_ingredients[:]
        ingredient = expected_ingredients.pop(from_index)
        expected_ingredients.insert(to_index, ingredient)
        assert burger_with_bun.ingredients == expected_ingredients
        assert burger_with_bun.ingredients.index(moved_ingredient) == to_index

    # 6. Тест расчета цены бургера (с мокированными зависимостями)
    def test_get_price_with_mocked_dependencies(self):
        burger = Burger()

        bun = Mock()
        bun.get_price.return_value = 150
        burger.set_buns(bun)

        ingredient_1 = Mock()
        ingredient_1.get_price.return_value = 20
        ingredient_2 = Mock()
        ingredient_2.get_price.return_value = 30
        burger.ingredients = [ingredient_1, ingredient_2]

        result = burger.get_price()

        assert result == 350
        bun.get_price.assert_called_once()
        ingredient_1.get_price.assert_called_once()
        ingredient_2.get_price.assert_called_once()

    # 7. Тест получения чека с разными ингредиентами (с мокированными зависимостями)
    def test_get_receipt_with_mocked_dependencies(self):
        burger = Burger()

        bun = Mock()
        bun.get_name.return_value = "mock bun"
        bun.get_price.return_value = 100
        burger.set_buns(bun)

        sauce = Mock()
        sauce.get_type.return_value = "SAUCE"
        sauce.get_name.return_value = "mock sauce"
        sauce.get_price.return_value = 50

        filling = Mock()
        filling.get_type.return_value = "FILLING"
        filling.get_name.return_value = "mock filling"
        filling.get_price.return_value = 70

        burger.ingredients = [sauce, filling]

        receipt = burger.get_receipt()

        expected_receipt = (
            "(==== mock bun ====)\n"
            "= sauce mock sauce =\n"
            "= filling mock filling =\n"
            "(==== mock bun ====)\n\n"
            "Price: 320"
        )
        assert receipt == expected_receipt
        assert bun.get_name.call_count == 2
        bun.get_price.assert_called_once()
        sauce.get_price.assert_called_once()
        filling.get_price.assert_called_once()
