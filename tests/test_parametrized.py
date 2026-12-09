import pytest


# ============================================================
# Задание A. Проверка HTTP-статусов
# ============================================================
@pytest.mark.parametrize("status_code", [200, 201, 204])
def test_allowed_status_codes(status_code):
    allowed = {200, 201, 204}
    assert status_code in allowed, f"Статус {status_code} не входит в список допустимых"


# ============================================================
# Задание B. Проверка стоимости заказа
# ============================================================
@pytest.mark.parametrize(
    "price, quantity, expected_total",
    [
        (100, 2, 200),
        (50, 3, 150),
        (10, 5, 50),
        (25, 4, 100),
    ],
)
def test_order_total(price, quantity, expected_total):
    assert price * quantity == expected_total, (
        f"{price} × {quantity} = {price * quantity}, ожидалось {expected_total}"
    )


# ============================================================
# Задание C. Проверка имён пользователей
# ============================================================
@pytest.mark.parametrize("name", ["Alex", "Maria", "Ivan", "Anna"])
def test_username_not_empty(name):
    assert name, "Имя не должно быть пустым"
    assert name.strip(), f"Имя '{name}' состоит только из пробелов"