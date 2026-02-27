from praktikum.ingredient_types import INGREDIENT_TYPE_FILLING, INGREDIENT_TYPE_SAUCE

# Типы ингредиентов для тестирования get_type
INGREDIENT_TYPE_CASES = [
    INGREDIENT_TYPE_SAUCE,
    INGREDIENT_TYPE_FILLING,
]

# Названия ингредиентов - разные классы эквивалентности
INGREDIENT_NAME_CASES = [
    "hot sauce",           # латиница
    "соус",                # кириллица
    "sauce123",            # с цифрами
]

# Цены ингредиентов - разные классы эквивалентности
INGREDIENT_PRICE_CASES = [
    0,
    100,
    99.99,
    500.5,
]

# Фиксированные значения 
DEFAULT_INGREDIENT_TYPE = INGREDIENT_TYPE_SAUCE
DEFAULT_INGREDIENT_NAME = "test sauce"
DEFAULT_INGREDIENT_PRICE = 100
