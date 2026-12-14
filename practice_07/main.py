
# Получаем исходные данные
K1, M, K2, P2, N2 = map(int, input().split())

# Создаём множества для возможных ответов
possible_P1 = set()
possible_N1 = set()

# Проверяем возможное количество квартир на одном этаже
for apartments in range(1, max(K1, K2) + 1):

    # Определяем подъезд квартиры K2
    entrance2 = (K2 - 1) // (M * apartments) + 1

    # Определяем этаж квартиры K2
    floor2 = ((K2 - 1) % (M * apartments)) // apartments + 1

    # Проверяем, совпадает ли расположение с известными данными
    if entrance2 == P2 and floor2 == N2:

        # Определяем подъезд квартиры K1
        entrance1 = (K1 - 1) // (M * apartments) + 1

        # Определяем этаж квартиры K1
        floor1 = ((K1 - 1) % (M * apartments)) // apartments + 1

        # Сохраняем найденные варианты
        possible_P1.add(entrance1)
        possible_N1.add(floor1)

# Проверяем, существуют ли подходящие варианты
if not possible_P1:
    print(-1, -1)
else:
    # Если ответ неоднозначен, выводим 0
    P1 = possible_P1.pop() if len(possible_P1) == 1 else 0
    N1 = possible_N1.pop() if len(possible_N1) == 1 else 0

    print(P1, N1)
