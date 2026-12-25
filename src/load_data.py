import csv


def load_data():
    data = []

    with open("data/source.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append(row)

    return data


data = load_data()
print(data[0])
print(len(data))