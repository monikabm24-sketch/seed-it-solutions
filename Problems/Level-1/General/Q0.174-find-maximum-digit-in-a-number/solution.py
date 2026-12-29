"""
Problem: Q0.174 - Find Maximum Digit in a Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    n = input().strip()
    max_digit = '0'

    for digit in n:
        if digit > max_digit:
            max_digit = digit

    print(max_digit)

if __name__ == '__main__':
    main()
