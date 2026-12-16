import csv
from collections import defaultdict

def load_csv(path):
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows

def count_rows(rows):
    return len(rows)

def average_price(rows):
    return sum(float(r["price"]) for r in rows) / len(rows)

def max_price_airline(rows):
    by_airline = defaultdict(list)
    for r in rows:
        by_airline[r["airline"]].append(float(r["price"]))
    best = max(by_airline, key=lambda a: sum(by_airline[a]) / len(by_airline[a]))
    return best, sum(by_airline[best]) / len(by_airline[best])

def price_by_days_left(rows):
    by_days = defaultdict(list)
    for r in rows:
        by_days[int(r["days_left"])].append(float(r["price"]))
    return {d: sum(v) / len(v) for d, v in sorted(by_days.items())}

def compare_groups(rows):
    short = [float(r["price"]) for r in rows if int(r["days_left"]) <= 14]
    long = [float(r["price"]) for r in rows if int(r["days_left"]) > 14]
    return sum(short) / len(short), sum(long) / len(long)

def price_per_day(rows):
    values = [float(r["price"]) / (int(r["days_left"]) + 1) for r in rows]
    return sum(values) / len(values)

if __name__ == "__main__":
    rows = load_csv("data/source.csv")

    lines = []
    lines.append(f"Строк в файле: {count_rows(rows)}")
    lines.append(f"Средняя цена билета: {average_price(rows):.2f} INR")

    air, air_val = max_price_airline(rows)
    lines.append(f"Авиакомпания с максимальной средней ценой: {air} ({air_val:.2f} INR)")

    by_days = price_by_days_left(rows)
    for d in [1, 7, 14, 30, 60]:
        if d in by_days:
            lines.append(f"Средняя цена за {d} дн. до вылета: {by_days[d]:.2f} INR")

    short_avg, long_avg = compare_groups(rows)
    lines.append(f"Средняя цена (<=14 дней): {short_avg:.2f} INR")
    lines.append(f"Средняя цена (>14 дней): {long_avg:.2f} INR")

    lines.append(f"Средняя цена за день ожидания: {price_per_day(rows):.2f} INR/день")

    text = "\n".join(lines)
    print(text)

    with open("results/answers.txt", "w", encoding="utf-8") as f:
        f.write(text)