DB_COLLECTION_SIZES = [
    ("buns", 3),
    ("ingredients", 6),
]

DB_AVAILABLE_METHOD_CASES = [
    ("available_buns", "buns", 3),
    ("available_ingredients", "ingredients", 6),
]

EXPECTED_BUN_NAMES = ["black bun", "white bun", "red bun"]

DB_AVAILABLE_VALUE_CASES = [
    ("available_buns", "get_name", EXPECTED_BUN_NAMES),
]
