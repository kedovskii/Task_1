# Task_1: Юнит-тестирование Stellar Burgers

## Note

- Для всего задания выбран подход **happy path**.
- Основной фокус тестов — проверка корректных сценариев работы публичных методов во всех модулях проекта.
- Негативные кейсы с невалидными входными данными, для которых в текущей реализации нет отдельной обработки, в тесты не включены.

## Структура

```
├── praktikum/              
│   ├── bun.py
│   ├── burger.py
│   ├── database.py
│   ├── ingredient.py
│   └── ingredient_types.py
│
└── tests/                  # 58 тестов
    ├── conftest.py         # Фикстуры
    ├── bun_test_data.py    # Данные для параметризации test_bun
    ├── burger_test_data.py # Данные для параметризации test_burger
    ├── database_test_data.py # Данные для параметризации test_database
    ├── ingredient_test_data.py # Данные для параметризации test_ingredient
    ├── test_bun.py         # 24 теста
    ├── test_burger.py      # 14 тестов
    ├── test_database.py    # 8 тестов
    └── test_ingredient.py  # 12 тестов
```

Итого: **58 тестов**.

## Запуск тестов

### Установка зависимостей
```bash
pip install -r requirements.txt
```

### Все тесты
```bash
pytest tests/ -v
```

### С отчетом о покрытии
```bash
pytest tests/ -v --cov=praktikum --cov-report=term-missing
```

## Актуальный результат проверки

- `58 passed`
- Покрытие `praktikum`: **100%**

