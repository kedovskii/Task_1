from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class TestDatabase:
    """Тесты для класса Database"""

    # Тест метода available_buns
    def test_available_buns_returns_list(self, database):
        """Проверяет, что available_buns возвращает список"""
        assert isinstance(database.available_buns(), list)

    def test_available_buns_returns_correct_count(self, database):
        """Проверяет, что available_buns возвращает ожидаемое количество булочек"""
        assert len(database.available_buns()) == 3

    def test_available_buns_contains_bun_instances(self, database):
        """Проверяет, что available_buns возвращает экземпляры Bun"""
        assert all(isinstance(item, Bun) for item in database.available_buns())

    def test_available_buns_contains_expected_names(self, database):
        """Проверяет, что available_buns содержит ожидаемые названия"""
        names = [bun.get_name() for bun in database.available_buns()]
        assert names == ["black bun", "white bun", "red bun"]

    # Тест метода available_ingredients
    def test_available_ingredients_returns_list(self, database):
        """Проверяет, что available_ingredients возвращает список"""
        assert isinstance(database.available_ingredients(), list)

    def test_available_ingredients_returns_correct_count(self, database):
        """Проверяет, что available_ingredients возвращает ожидаемое количество"""
        assert len(database.available_ingredients()) == 6

    def test_available_ingredients_contains_ingredient_instances(self, database):
        """Проверяет, что available_ingredients возвращает экземпляры Ingredient"""
        assert all(isinstance(item, Ingredient) for item in database.available_ingredients())
