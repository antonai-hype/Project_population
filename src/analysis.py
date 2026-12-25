from load_data import load_data


def count_rows(data):
    return len(data)


def average_population(data):
    total = 0

    for row in data:
        total += row["pop"]

    return total / len(data)




#Максимальное население за все врвемя (у нас 2007 год)
def max_population(data):
    max_pop = 0
    country = ""

    for row in data:
        if row["year"] == 2007:
            if row["pop"] > max_pop:
                max_pop = row["pop"]
                country = row["country"]

    return country, max_pop

#Население по годам
def population_by_year(data):
    years = {}

    for row in data:
        year = row["year"]

        if year not in years:
            years[year] = 0

        years[year] += row["pop"]

    return years

#Сравнение Китая и Индии

def compare_countries(data):
    china = 0
    india = 0

    for row in data:
        if row["year"] == 2007:
            if row["country"] == "China":
                china = row["pop"]
            elif row["country"] == "India":
                india = row["pop"]

    return china, india


# Общие ВВП страны
def average_gdp(data):
    total = 0

    for row in data:
        gdp = row["pop"] * row["gdpPercap"]
        total += gdp

    return total / len(data)


data = load_data()

country, max_pop = max_population(data)
china, india = compare_countries(data)

print("Количество строк:", count_rows(data))
print("Среднее население:", average_population(data))
print("Страна с максимальным населением:", country, max_pop)
print("Население по годам:", population_by_year(data))
print("Население Китая:", china)
print("Население Индии:", india)
print("Разница:", china - india)
print("Средний ВВП:", average_gdp(data))

with open("results/answers.txt", "w", encoding="utf-8") as file:
    print("Количество строк:", count_rows(data), file=file)
    print("Среднее население:", average_population(data), file=file)
    print("Страна с максимальным населением:", country, max_pop, file=file)
    print("Население по годам:", population_by_year(data), file=file)
    print("Население Китая:", china, file=file)
    print("Население Индии:", india, file=file)
    print("Разница:", china - india, file=file)
    print("Средний ВВП:", average_gdp(data), file=file)
