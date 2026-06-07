#T6 ч7
print("ВВОДНЫЕ ДАННЫЕ:")
S = int(input('Расстояние (км): '))
V = int(input('Средняя скорость (км/ч): '))
toplivo = int(input('Расход топливана на 100 км. (л): '))
price = float(input('Стоимость 1 литра топлива (руб.коп): '))

time = S/V
kolvo = S * toplivo / 100
priseS = (toplivo * S * price) / 100
print(f'Время в пути: {round(time / 24)} день/дней и {round(time % 24)} час(а, ов) без остановок')
print(f'Количество топлива на маршрут: {round(kolvo)} литров.')
print(f'Стоимость топлива на маршрут: {round(priseS)} рублей')