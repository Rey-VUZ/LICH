#!/bin/bash

read -r -p "Введите массу в кг: " weight
read -r -p "Введите рост в метрах: " height

BMI=$((weight/(height*height)))

echo "ИМТ: $BMI"
