import csv


def load_data():
    data = []

    with open("data/source.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["year"] = int(row["year"])
            row["pop"] = int(row["pop"])
            row["lifeExp"] = float(row["lifeExp"])
            row["gdpPercap"] = float(row["gdpPercap"])

            data.append(row)

    return data
