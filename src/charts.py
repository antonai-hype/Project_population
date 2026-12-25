import matplotlib.pyplot as plt
from load_data import load_data

# Линейный график
def line_chart(data):
    years = {}

    for row in data:
        year = row["year"]

        if year not in years:
            years[year] = 0

        years[year] += row["pop"]

    fig, ax = plt.subplots()

    ax.plot(list(years.keys()), list(years.values()))

    ax.set_title("Население выбранных стран по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Население, чел.")

    fig.savefig("charts/by_year.png", dpi=160, bbox_inches="tight")


#Столбчатый гарфик

def bar_chart(data):
    continents = {}

    for row in data:
        if row["year"] == 2007:
            continent = row["continent"]

            if continent not in continents:
                continents[continent] = 0

            continents[continent] += row["pop"]

    fig, ax = plt.subplots()

    ax.bar(list(continents.keys()), list(continents.values()))

    ax.set_title("Население выбранных стран по континентам в 2007 году")
    ax.set_xlabel("Континент")
    ax.set_ylabel("Население, чел.")
    ax.set_ylim(bottom=0)

    fig.savefig("charts/by_continent.png", dpi=160, bbox_inches="tight")

# Гистограмма

def histogram(data):
    population = []

    for row in data:
        population.append(row["pop"])

    fig, ax = plt.subplots()

    ax.hist(population, bins=10, edgecolor="black")

    ax.set_title("Распределение численности населения")
    ax.set_xlabel("Население, чел.")
    ax.set_ylabel("Количество записей")

    fig.savefig("charts/histogram.png", dpi=160, bbox_inches="tight")

#Точечный график

def scatter_chart(data):
    gdp = []
    life = []

    for row in data:
        gdp.append(row["gdpPercap"])
        life.append(row["lifeExp"])

    fig, ax = plt.subplots()

    ax.scatter(gdp, life)

    ax.set_title("ВВП на душу населения и продолжительность жизни")
    ax.set_xlabel("ВВП на душу населения, долл.")
    ax.set_ylabel("Продолжительность жизни, лет")

    fig.savefig("charts/scatter.png", dpi=160, bbox_inches="tight")



data = load_data()
line_chart(data)
bar_chart(data)
histogram(data)
scatter_chart(data)
plt.show()