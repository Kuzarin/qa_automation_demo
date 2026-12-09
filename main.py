import json

# 1. Загружаем ответ из файла
with open("response.json", encoding="utf-8") as f:
    response = json.load(f)

# 2. Извлекаем вложенные объекты
user = response["user"]
orders = user["orders"]

# 3. Проверки
assert response["status"] == "success", f"Ожидался статус 'success', получен: {response['status']}"
assert user["id"] == 42, f"Ожидался ID 42, получен: {user['id']}"
assert user["name"] == "Alex", f"Ожидалось имя 'Alex', получено: {user['name']}"
assert user["active"] is True, "Пользователь должен быть активным"
assert len(orders) == 3, f"Ожидалось 3 заказа, получено: {len(orders)}"

total = sum(order["amount"] for order in orders)
assert total == 500, f"Ожидалась сумма 500, получено: {total}"

for order in orders:
    assert order["amount"] > 0, f"Заказ {order['id']} имеет неположительную сумму: {order['amount']}"

order_ids = [order["id"] for order in orders]
assert 102 in order_ids, f"Заказ с ID 102 не найден. ID заказов: {order_ids}"

print("✅ Все проверки пройдены")