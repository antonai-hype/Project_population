from load_data import load_data


def count_rows(data):
    return len(data)


def average_population(data):
    total = 0

    for row in data:
        total += row["pop"]

    return total / len(data)



data = load_data()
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




print("Количество строк:", count_rows(data))
print("Среднее население:", average_population(data))
print("Страна с максимальным населением:", max_population(data))
print("Население по годам:", population_by_year(data))