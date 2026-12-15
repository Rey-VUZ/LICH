#!/bin/bash

for i in {1..20}; do
    if [ $((i % 2)) -eq 0 ]; then

        echo "Счетчик: $i";
    elif [ $i -eq 15 ]; then
        break
    elif [ $((i % 2)) -ne 0 ]; then
        continue
    fi
done
