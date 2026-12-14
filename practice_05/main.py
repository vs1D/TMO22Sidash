
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def raise_price(self, amount):
        self.price += amount
        return self.price


# Создаём два независимых объекта
a = Product("Тетрадь", 22)
b = Product("Ручка", 19)

# Выводим начальные данные
print(a.name, a.price)
print(b.name, b.price)

# Увеличиваем цену первого товара
print(a.raise_price(2))

# Сравниваем цены после изменения
print(a.price, b.price)
