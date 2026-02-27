from unittest.mock import Mock

from praktikum.burger import Burger


class TestBurger:
    """
    Тесты для класса Burger.

    Scope: покрываем happy path.
    Негативные кейсы с невалидными индексами для remove/move
    не включены, так как отдельная обработка таких ситуаций
    в реализации отсутствует.
    """

    # Тест метода set_buns — проверяем через get_price
    def test_set_buns_affects_price(self):
        """Проверяет, что set_buns влияет на цену бургера"""
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = 100
        
        burger.set_buns(bun)
        price = burger.get_price()
        
        assert price == 200  # bun price * 2
        bun.get_price.assert_called()

    def test_set_buns_affects_receipt(self):
        """Проверяет, что set_buns влияет на чек"""
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = "test bun"
        bun.get_price.return_value = 100
        
        burger.set_buns(bun)
        receipt = burger.get_receipt()
        
        assert "(==== test bun ====)" in receipt

    # Тест метода add_ingredient — проверяем через get_price
    def test_add_ingredient_increases_price(self):
        """Проверяет, что add_ingredient увеличивает цену"""
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = 100
        burger.set_buns(bun)
        
        ingredient = Mock()
        ingredient.get_price.return_value = 50
        
        burger.add_ingredient(ingredient)
        
        assert burger.get_price() == 250  # 100*2 + 50

    def test_add_ingredient_appears_in_receipt(self):
        """Проверяет, что add_ingredient добавляет ингредиент в чек"""
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = "bun"
        bun.get_price.return_value = 100
        burger.set_buns(bun)
        
        ingredient = Mock()
        ingredient.get_type.return_value = "SAUCE"
        ingredient.get_name.return_value = "ketchup"
        ingredient.get_price.return_value = 50
        
        burger.add_ingredient(ingredient)
        
        assert "= sauce ketchup =" in burger.get_receipt()

    # Тест метода remove_ingredient — проверяем через get_price
    def test_remove_ingredient_decreases_price(self):
        """Проверяет, что remove_ingredient уменьшает цену"""
        burger = Burger()
        bun = Mock()
        bun.get_price.return_value = 100
        burger.set_buns(bun)
        
        ingredient1 = Mock()
        ingredient1.get_price.return_value = 50
        ingredient2 = Mock()
        ingredient2.get_price.return_value = 30
        
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        
        burger.remove_ingredient(0)  # удаляем первый (50)
        
        assert burger.get_price() == 230  # 100*2 + 30

    def test_remove_ingredient_removes_from_receipt(self):
        """Проверяет, что remove_ingredient удаляет ингредиент из чека"""
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = "bun"
        bun.get_price.return_value = 100
        burger.set_buns(bun)
        
        ingredient1 = Mock()
        ingredient1.get_type.return_value = "SAUCE"
        ingredient1.get_name.return_value = "ketchup"
        ingredient1.get_price.return_value = 50
        
        ingredient2 = Mock()
        ingredient2.get_type.return_value = "FILLING"
        ingredient2.get_name.return_value = "cutlet"
        ingredient2.get_price.return_value = 100
        
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        burger.remove_ingredient(0)
        
        receipt = burger.get_receipt()
        assert "ketchup" not in receipt
        assert "cutlet" in receipt

    # Тест метода move_ingredient — проверяем через get_receipt
    def test_move_ingredient_changes_order_in_receipt(self):
        """Проверяет, что move_ingredient меняет порядок в чеке"""
        burger = Burger()
        bun = Mock()
        bun.get_name.return_value = "bun"
        bun.get_price.return_value = 100
        burger.set_buns(bun)
        
        ingredient1 = Mock()
        ingredient1.get_type.return_value = "SAUCE"
        ingredient1.get_name.return_value = "first"
        ingredient1.get_price.return_value = 10
        
        ingredient2 = Mock()
        ingredient2.get_type.return_value = "FILLING"
        ingredient2.get_name.return_value = "second"
        ingredient2.get_price.return_value = 20
        
        burger.add_ingredient(ingredient1)
        burger.add_ingredient(ingredient2)
        
        burger.move_ingredient(0, 1)  # перемещаем first на позицию 1
        
        receipt = burger.get_receipt()
        # После перемещения second должен быть перед first
        assert receipt.index("second") < receipt.index("first")

    # Тест метода get_price
    def test_get_price_calculates_correctly(self):
        """Проверяет корректный расчет цены"""
        burger = Burger()
        
        bun = Mock()
        bun.get_price.return_value = 150
        burger.set_buns(bun)
        
        ingredient_1 = Mock()
        ingredient_1.get_price.return_value = 20
        ingredient_2 = Mock()
        ingredient_2.get_price.return_value = 30
        
        burger.add_ingredient(ingredient_1)
        burger.add_ingredient(ingredient_2)
        
        result = burger.get_price()
        
        assert result == 350  # 150*2 + 20 + 30
        bun.get_price.assert_called()
        ingredient_1.get_price.assert_called()
        ingredient_2.get_price.assert_called()

    # Тест метода get_receipt
    def test_get_receipt_formats_correctly(self):
        """Проверяет корректное форматирование чека"""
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
        
        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)
        
        receipt = burger.get_receipt()
        
        expected_receipt = (
            "(==== mock bun ====)\n"
            "= sauce mock sauce =\n"
            "= filling mock filling =\n"
            "(==== mock bun ====)\n\n"
            "Price: 320"
        )
        assert receipt == expected_receipt
