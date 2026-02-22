import pytest

from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from tests.database_test_data import (
    DB_AVAILABLE_METHOD_CASES,
    DB_AVAILABLE_VALUE_CASES,
    DB_COLLECTION_SIZES,
)


class TestDatabase:
    """Тесты для класса Database"""

    # 1. Тест инициализации базы данных
    def test_database_initialization(self, database):
        assert isinstance(database.buns, list)
        assert isinstance(database.ingredients, list)

    # 2. Тест что база данных содержит ожидаемое количество элементов
    @pytest.mark.parametrize("attribute_name,expected_count", DB_COLLECTION_SIZES)
    def test_database_has_expected_counts(self, database, attribute_name, expected_count):
        collection = getattr(database, attribute_name)
        assert len(collection) == expected_count

    # 3. Тест что методы available_* возвращают список с ожидаемой длиной
    @pytest.mark.parametrize("method_name,attribute_name,expected_count", DB_AVAILABLE_METHOD_CASES)
    def test_available_methods_return_list(self, database, method_name, attribute_name, expected_count):
        available_items = getattr(database, method_name)()
        assert isinstance(available_items, list)
        assert len(available_items) == expected_count
        assert available_items is getattr(database, attribute_name)

    # 4. Тест что все элементы являются экземплярами ожидаемого класса
    @pytest.mark.parametrize("method_name,expected_class", [
        ("available_buns", Bun),
        ("available_ingredients", Ingredient),
    ])
    def test_available_items_are_expected_instances(self, database, method_name, expected_class):
        available_items = getattr(database, method_name)()
        assert all(isinstance(item, expected_class) for item in available_items)

    # 5. Тест что available_* возвращают ожидаемые значения
    @pytest.mark.parametrize("method_name,getter_name,expected_values", DB_AVAILABLE_VALUE_CASES)
    def test_available_items_contains_expected_values(self, database, method_name, getter_name, expected_values):
        values = [getattr(item, getter_name)() for item in getattr(database, method_name)()]
        assert values == expected_values
