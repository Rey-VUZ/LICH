#!/bin/bash


df -h | awk '
    NR == 1 { next }
    {
        usage = $5
        sub(/%/, "", usage)

        printf "%-25s %5s\n", $1, $5

        if (usage + 0 > 90) {
            printf "  ⚠  ВНИМАНИЕ: файловая система %s заполнена на %s%%\n", $1, usage
        }
    }
'
