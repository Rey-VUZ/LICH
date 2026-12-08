#!/bin/bash

# Присваивание
read -r -p "Введите текущий год: " CURRENT_YEAR
read -r -p "Введите год вашего рождения: " BIRTH_YEAR

# Вычисление (Арифметика)
AGE=$((CURRENT_YEAR - BIRTH_YEAR))

# Вывод с интерполяцией
echo "Текущий год: $CURRENT_YEAR"
echo "Ваш примерный возраст: $AGE"
