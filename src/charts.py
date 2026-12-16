import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import csv
from collections import defaultdict
import numpy as np

# --- Читаем CSV ---
rows = []
with open("data/source.csv", "r", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rows.append(r)

# --- NumPy блок ---
prices = np.array([float(r["price"]) for r in rows])
print("Форма массива цен:", prices.shape)
print("Среднее:", prices.mean())
print("Максимум:", prices.max())

above = prices[prices > prices.mean()]
print("Цен выше среднего:", len(above))

table = np.array([[float(r["price"]), int(r["days_left"])] for r in rows])
print("Форма таблицы:", table.shape)
print("Первые 3 строки, 2 столбца:")
print(table[:3, :2])

# --- 1. Линия: средняя цена по days_left ---
by_days = defaultdict(list)
for r in rows:
    by_days[int(r["days_left"])].append(float(r["price"]))
days = sorted(by_days.keys())
avg_prices = [sum(by_days[d]) / len(by_days[d]) for d in days]

fig, ax = plt.subplots()
ax.plot(days, avg_prices)
ax.set_title("Средняя цена билета по мере приближения вылета")
ax.set_xlabel("Дней до вылета")
ax.set_ylabel("Средняя цена, INR")
fig.savefig("charts/line_by_days.png", dpi=160, bbox_inches="tight")
plt.close(fig)

# --- 2. Столбцы: средняя цена по авиакомпаниям ---
by_airline = defaultdict(list)
for r in rows:
    by_airline[r["airline"]].append(float(r["price"]))
airlines = sorted(by_airline.keys())
airline_avgs = [sum(by_airline[a]) / len(by_airline[a]) for a in airlines]

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(airlines, airline_avgs)
ax.set_title("Средняя цена по авиакомпаниям")
ax.set_xlabel("Авиакомпания")
ax.set_ylabel("Средняя цена, INR")
ax.set_ylim(bottom=0)
plt.xticks(rotation=45, ha="right")
fig.savefig("charts/bar_by_airline.png", dpi=160, bbox_inches="tight")
plt.close(fig)

# --- 3. Гистограмма: распределение цен ---
prices_list = [float(r["price"]) for r in rows]
fig, ax = plt.subplots()
ax.hist(prices_list, bins=30)
ax.set_title("Распределение цен на билеты")
ax.set_xlabel("Цена, INR")
ax.set_ylabel("Количество наблюдений")
fig.savefig("charts/hist_price.png", dpi=160, bbox_inches="tight")
plt.close(fig)

# --- 4. Scatter: days_left vs price ---
fig, ax = plt.subplots()
ax.scatter([int(r["days_left"]) for r in rows], prices_list, alpha=0.3, s=5)
ax.set_title("Цена билета в зависимости от дней до вылета")
ax.set_xlabel("Дней до вылета")
ax.set_ylabel("Цена, INR")
fig.savefig("charts/scatter_days_price.png", dpi=160, bbox_inches="tight")
plt.close(fig)

print("Графики сохранены в charts/")