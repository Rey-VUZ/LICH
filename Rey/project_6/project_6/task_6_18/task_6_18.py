import psycopg2
import pandas as pd

# Параметры подключения к контейнеру postgres_student (база student_task, порт 5435)
DB_CONFIG = {
    "host": "localhost",
    "port": 5435,
    "dbname": "student_task",
    "user": "postgres",
    "password": "student",
}

# 1. Подключение к PostgreSQL
conn = psycopg2.connect(**DB_CONFIG)
print("1. Подключение к PostgreSQL установлено успешно.\n")

# 2. Выполнение JOIN-запроса и загрузка в pandas DataFrame
query = """
SELECT
    p.id AS product_id,
    p.name AS product_name,
    p.category,
    pr.id AS price_id,
    pr.price,
    pr.created_at
FROM prices pr
JOIN products p ON pr.product_id = p.id;
"""

with conn.cursor() as cur:
    cur.execute(query)
    columns = [desc[0] for desc in cur.description]
    rows = cur.fetchall()

df = pd.DataFrame(rows, columns=columns)
df["price"] = df["price"].astype(float)
print(f"2. Загружено записей в DataFrame: {len(df)}\n")

# 3. Основные статистические показатели по столбцу price
mean_price = df["price"].mean()
median_price = df["price"].median()
std_price = df["price"].std()
min_price = df["price"].min()
max_price = df["price"].max()

print("3. Статистика по ценам:")
print(f"   Среднее значение:       {mean_price:,.2f} руб.")
print(f"   Медиана:                {median_price:,.2f} руб.")
print(f"   Стандартное отклонение: {std_price:,.2f} руб.")
print(f"   Минимальная цена:       {min_price:,.2f} руб.")
print(f"   Максимальная цена:      {max_price:,.2f} руб.\n")

# 4. Квартили Q1, Q2, Q3, межквартильный размах IQR и товары с ценой выше Q3
q1 = df["price"].quantile(0.25)
q2 = df["price"].quantile(0.50)
q3 = df["price"].quantile(0.75)
iqr = q3 - q1

print("4. Квартили и IQR:")
print(f"   Q1 (25%): {q1:,.2f} руб.")
print(f"   Q2 (медиана, 50%): {q2:,.2f} руб.")
print(f"   Q3 (75%): {q3:,.2f} руб.")
print(f"   IQR (Q3 - Q1): {iqr:,.2f} руб.\n")

outliers = df[df["price"] > q3][["product_id", "product_name", "category", "price"]]
outliers_unique = outliers.drop_duplicates(subset=["product_id", "product_name", "category"])

print(f"   Товары с ценой выше Q3 ({q3:,.2f} руб.):")
for _, row in outliers_unique.iterrows():
    print(f"   - {row['product_name']} (категория: {row['category']}) — {row['price']:,.2f} руб.")
print()

# 5. Группировка по категории: количество записей, средняя, медиана, ст. отклонение
category_stats = (
    df.groupby("category")["price"]
    .agg(
        prices_count="count",
        mean_price="mean",
        median_price="median",
        std_price="std",
    )
    .sort_values(by="mean_price", ascending=False)
)

print("5. Статистика по категориям (отсортировано по убыванию средней цены):")
for category, row in category_stats.iterrows():
    std_str = f"{row['std_price']:,.2f} руб." if pd.notna(row["std_price"]) else "—"
    print(
        f"   {category}: "
        f"записей={int(row['prices_count'])}, "
        f"средняя={row['mean_price']:,.2f} руб., "
        f"медиана={row['median_price']:,.2f} руб., "
        f"ст.откл.={std_str}"
    )
print()

# 6. Для каждого товара min, max цену и разницу; топ-5 с наибольшим разбросом
product_spread = (
    df.groupby(["product_id", "product_name", "category"])["price"]
    .agg(min_price="min", max_price="max")
    .reset_index()
)
product_spread["spread"] = product_spread["max_price"] - product_spread["min_price"]

top5_spread = product_spread.sort_values(by="spread", ascending=False).head(5)

print("6. Пять товаров с наибольшим разбросом цен (max - min):")
for _, row in top5_spread.iterrows():
    print(
        f"   - {row['product_name']} ({row['category']}): "
        f"min={row['min_price']:,.2f} руб., "
        f"max={row['max_price']:,.2f} руб., "
        f"разница={row['spread']:,.2f} руб."
    )

# Закрываем соединение
conn.close()