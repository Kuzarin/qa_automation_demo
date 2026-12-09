import json
import pytest


# Фикстура: загружает response.json один раз и отдаёт во все тесты.
# scope="module" — файл читается один раз за весь модуль (быстрее).
@pytest.fixture(scope="module")
def response():
    with open("response.json", encoding="utf-8") as f:
        return json.load(f)


# 1. Статус должен быть success
def test_status(response):
    assert response["status"] == "success"


# 2. ID пользователя должен быть 42
def test_user_id(response):
    assert response["user"]["id"] == 42


# 3. Имя пользователя должно быть Alex
def test_user_name(response):
    assert response["user"]["name"] == "Alex"


# 4. Количество заказов должно быть 3
def test_orders_count(response):
    assert len(response["user"]["orders"]) == 3


# 5. Сумма всех заказов должна быть 500
def test_orders_total(response):
    total = sum(order["amount"] for order in response["user"]["orders"])
    assert total == 500


# 6. Все заказы должны иметь положительную сумму
def test_orders_positive_amount(response):
    for order in response["user"]["orders"]:
        assert order["amount"] > 0, (
            f"Заказ {order['id']} имеет неположительную сумму: {order['amount']}"
        )


# 7. (Доп.) Среди заказов есть заказ с ID 102
def test_order_102_exists(response):
    order_ids = [order["id"] for order in response["user"]["orders"]]
    assert 102 in order_ids, f"Заказ с ID 102 не найден. ID заказов: {order_ids}"