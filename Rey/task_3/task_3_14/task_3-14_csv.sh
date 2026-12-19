#!/bin/bash

echo "=== Названия товаров ==="
awk -F',' '{ print $2 }' data.csv

echo
echo "=== Товары дороже 20 ==="
awk -F',' '$3 > 20' data.csv

echo
echo "=== Общая стоимость ==="
awk -F',' '{ sum += $3 } END { print sum }' data.csv
