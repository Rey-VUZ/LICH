#!/bin/bash

# Выводим заголовок таблицы
printf "%-20s %8s %8s %8s %8s\n" "Файл" "A" "T" "G" "C"
printf "%-20s %8s %8s %8s %8s\n" "--------------------" "--------" "--------" "--------" "--------"

for file in *.fasta; do
    # Если маска не раскрылась (файлов нет) — *.fasta остаётся как есть
    [ -e "$file" ] || continue

    # Пропускаем файлы размером 0 байт
    if [ ! -s "$file" ]; then
        echo "Пропущен пустой файл: $file" >&2
        continue
    fi

    # Подсчёт нуклеотидов через awk:
    #  - пропускаем строки заголовков (начинаются с ">")
    #  - приводим всё к верхнему регистру (чтобы a == A)
    #  - считаем A, T, G, C посимвольно
    read -r A T G C < <(awk '
        !/^>/ {
            line = toupper($0)
            n = length(line)
            for (i = 1; i <= n; i++) {
                c = substr(line, i, 1)
                if      (c == "A") a++
                else if (c == "T") t++
                else if (c == "G") g++
                else if (c == "C") cc++
            }
        }
        END { printf "%d %d %d %d", a, t, g, cc }
    ' "$file")

    printf "%-20s %8d %8d %8d %8d\n" "$file" "$A" "$T" "$G" "$C"
done
