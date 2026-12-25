import numpy as np
from load_data import load_data

data = load_data()

population = []

for row in data:
    population.append(row["pop"])

values = np.array(population)

print("Форма массива:", values.shape)
print("Среднее население:", values.mean())
print("Максимальное население:", values.max())
above_average = values[values > values.mean()]
print("Количество значений выше среднего:", len(above_average))

#Двумерный массив NumPy
table = []

for row in data:
    table.append([row["pop"], row["lifeExp"]])

table = np.array(table)

np.set_printoptions(suppress=True)
print("Форма таблицы:", table.shape)
print("Первые три строки:")
print(table[:3, :2])

