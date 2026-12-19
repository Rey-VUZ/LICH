#!/bin/bash

awk '{ print $1 }' students.txt

awk '{ print $NF }' students.txt

awk '{ print NR": "$1 }' students.txt
