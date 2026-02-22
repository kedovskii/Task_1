import pytest
from praktikum.database import Database
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


@pytest.fixture
def burger():
    return Burger()


@pytest.fixture
def burger_with_bun():
    burger = Burger()
    burger.set_buns(Bun("black bun", 100))
    return burger


@pytest.fixture
def ingredients_pack():
    return [
        Ingredient(INGREDIENT_TYPE_SAUCE, "sauce1", 100),
        Ingredient(INGREDIENT_TYPE_FILLING, "filling1", 150),
        Ingredient(INGREDIENT_TYPE_SAUCE, "sauce2", 200),
        Ingredient(INGREDIENT_TYPE_FILLING, "filling2", 250),
    ]


@pytest.fixture
def database():
    return Database()
