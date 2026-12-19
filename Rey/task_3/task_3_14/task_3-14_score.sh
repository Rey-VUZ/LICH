#!/bin/bash

echo "=== Оценка выше 80 ==="
awk '$2 > 80' students.txt


echo
echo "=== Оценка ниже 70 ==="
awk '$2 < 70' students.txt


echo
echo "=== Первая строка файла ==="
awk 'NR == 1' students.txt
