from load_data import load_data


def count_rows(data):
    return len(data)


def average_population(data):
    total = 0

    for row in data:
        total += row["pop"]

    return total / len(data)


data = load_data()

print("Количество строк:", count_rows(data))
print("Среднее население:", average_population(data))