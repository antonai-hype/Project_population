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







data = load_data()

line_chart(data)

plt.show()