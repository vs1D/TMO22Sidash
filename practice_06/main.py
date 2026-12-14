
class Instrument:
    def __init__(self, name):
        self.name = name

    def play(self):
        return "Общее действие"


class Piano(Instrument):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color

    def play(self):
        return "Динь"


class Drum(Instrument):
    def play(self):
        return "Бум"


# Создаём объекты
first = Piano("Пианино 4", "белое")
second = Drum("Барабан 4")

# Выводим имя и результат метода для каждого объекта
for instrument in [first, second]:
    print(instrument.name, instrument.play())

# Выводим дополнительный атрибут первого объекта
print(first.color)
