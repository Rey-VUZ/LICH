import psycopg2

# Параметры подключения к базе данных
# Вариант для базы student_task (таблицы products, prices, suppliers):
DB_CONFIG = {
    "host": "localhost",
    "port": 5435,
    "dbname": "student_task",
    "user": "postgres",
    "password": "student",
}

# Если нужно подключиться к базе testdb (students, courses, enrollments на порту 5432),
# замените значения выше на:
# "port": 5432, "dbname": "testdb", "password": "..." (пароль из вашего docker-compose)

try:
    # Устанавливаем соединение с СУБД
    conn = psycopg2.connect(**DB_CONFIG)

    # Создаём курсор и выполняем SQL-запрос
    with conn.cursor() as cur:
        cur.execute("SELECT version();")  # любой SQL-запрос
        result = cur.fetchone()
        print("Подключение успешно!")
        print("Версия PostgreSQL:", result[0])

        # Пример запроса к таблице (раскомментируйте при необходимости):
        # cur.execute("SELECT id, name, category FROM products LIMIT 5;")
        # for row in cur.fetchall():
        #     print(row)

    # Закрываем соединение
    conn.close()

except psycopg2.Error as e:
    print("Ошибка при работе с PostgreSQL:", e)