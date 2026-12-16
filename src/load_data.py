import csv

def load_csv(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows

if __name__ == "__main__":
    data = load_csv("data/source.csv")
    print("Строк прочитано:", len(data))
    print("Пример строки:", data[0])