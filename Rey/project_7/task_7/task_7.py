import psycopg2
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Настройка шрифтов для корректного отображения кириллицы
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

# Параметры подключения к контейнеру postgres_student
DB_CONFIG = {
    "host": "localhost",
    "port": 5435,
    "dbname": "student_task",
    "user": "postgres",
    "password": "student",
}

# 1. Подключение и загрузка данных JOIN
conn = psycopg2.connect(**DB_CONFIG)
query = """
SELECT
    p.id AS product_id,
    p.name AS product_name,
    p.category,
    pr.id AS price_id,
    pr.price
FROM prices pr
JOIN products p ON pr.product_id = p.id;
"""
with conn.cursor() as cur:
    cur.execute(query)
    columns = [desc[0] for desc in cur.description]
    rows = cur.fetchall()
conn.close()

df = pd.DataFrame(rows, columns=columns)
df["price"] = df["price"].astype(float)

# Расчёт статистик
mean_price = df["price"].mean()
median_price = df["price"].median()
std_price = df["price"].std()
min_price = df["price"].min()
max_price = df["price"].max()
q1 = df["price"].quantile(0.25)
q2 = df["price"].quantile(0.50)
q3 = df["price"].quantile(0.75)
iqr = q3 - q1

# ==========================================================
# ГРАФИК 1: Гистограмма распределения цен + статистические метрики
# ==========================================================
plt.figure(figsize=(10, 6))
sns.histplot(df["price"], bins=25, kde=True, color="steelblue", edgecolor="black")

plt.axvline(mean_price, color="red", linestyle="--", linewidth=2,
            label=f"Среднее: {mean_price:,.2f} руб.")
plt.axvline(median_price, color="green", linestyle="-", linewidth=2,
            label=f"Медиана: {median_price:,.2f} руб.")
plt.axvline(q1, color="orange", linestyle=":", linewidth=2,
            label=f"Q1: {q1:,.2f} руб.")
plt.axvline(q3, color="purple", linestyle=":", linewidth=2,
            label=f"Q3: {q3:,.2f} руб.")

plt.title("Распределение цен товаров с основными статистическими метриками")
plt.xlabel("Цена, руб.")
plt.ylabel("Количество записей (частота)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("plot_1_price_distribution.png", dpi=150)
plt.show()

# ==========================================================
# ГРАФИК 2: Boxplot по категориям (медиана, IQR, средние, выбросы)
# ==========================================================
plt.figure(figsize=(12, 6))
sns.boxplot(data=df, x="category", y="price", hue="category", palette="Set2",
            showmeans=True, legend=False,
            meanprops={"marker": "D", "markerfacecolor": "red", "markeredgecolor": "red", "markersize": 7})
plt.title("Распределение цен по категориям товаров (Boxplot)\nКрасный ромб — среднее значение")
plt.xlabel("Категория")
plt.ylabel("Цена, руб.")
plt.xticks(rotation=20)
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("plot_2_boxplot_by_category.png", dpi=150)
plt.show()

# ==========================================================
# ГРАФИК 3: Столбчатая диаграмма средних и медианных цен по категориям
# ==========================================================
cat_stats = (
    df.groupby("category")["price"]
    .agg(mean_price="mean", median_price="median", std_price="std")
    .sort_values(by="mean_price", ascending=False)
)

x = np.arange(len(cat_stats.index))
width = 0.38

plt.figure(figsize=(12, 6))
plt.bar(x - width/2, cat_stats["mean_price"], width, yerr=cat_stats["std_price"],
        capsize=5, label="Средняя цена (с ст. отклонением)", color="cornflowerblue")
plt.bar(x + width/2, cat_stats["median_price"], width,
        label="Медианная цена", color="mediumseagreen")

plt.xticks(x, cat_stats.index, rotation=20)
plt.title("Средняя и медианная цена по категориям товаров")
plt.xlabel("Категория")
plt.ylabel("Цена, руб.")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig("plot_3_category_means.png", dpi=150)
plt.show()

# ==========================================================
# ГРАФИК 4: Топ-10 товаров с наибольшим разбросом цен (Max - Min)
# ==========================================================
spread_df = (
    df.groupby(["product_name", "category"])["price"]
    .agg(min_price="min", max_price="max")
    .reset_index()
)
spread_df["spread"] = spread_df["max_price"] - spread_df["min_price"]
top10 = spread_df.sort_values(by="spread", ascending=False).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(data=top10, y="product_name", x="spread", hue="category", dodge=False)
plt.title("Топ-10 товаров с наибольшим разбросом цен (Max − Min)")
plt.xlabel("Разброс цены, руб.")
plt.ylabel("Товар")
plt.legend(title="Категория", bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig("plot_4_top_spread.png", dpi=150)
plt.show()

# ==========================================================
# ПОИСК АНОМАЛИЙ (метод IQR и Z-score)
# ==========================================================
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

anomalies_iqr = df[(df["price"] < lower_bound) | (df["price"] > upper_bound)]

print("=== СТАТИСТИЧЕСКИЕ ПОКАЗАТЕЛИ ===")
print(f"Среднее: {mean_price:,.2f} руб.")
print(f"Медиана: {median_price:,.2f} руб.")
print(f"Ст. отклонение: {std_price:,.2f} руб.")
print(f"Q1: {q1:,.2f} руб., Q3: {q3:,.2f} руб., IQR: {iqr:,.2f} руб.")
print(f"Границы аномалий по IQR: < {lower_bound:,.2f} руб. или > {upper_bound:,.2f} руб.\n")

print(f"Найдено потенциальных аномалий (выбросов по IQR): {len(anomalies_iqr)} записей")
unique_anomalies = anomalies_iqr[["product_name", "category", "price"]].drop_duplicates()
print("Уникальные товары-аномалии (примеры / все):")
print(unique_anomalies.sort_values(by="price", ascending=False).to_string(index=False))