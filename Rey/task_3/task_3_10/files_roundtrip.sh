#!/bin/bash

# Создание 10 файлов с помощью цикла for
for i in {1..10}; do
    echo "Это тестовый файл номер $i" > "test${i}.txt"
done

# Удаление файлов в обратном порядке (от 10 к 1) с помощью цикла while
i=10
while [ "$i" -ge 1 ]; do
    rm -v "test${i}.txt"
    i=$((i - 1))
done

