"""
Problem: Q0.56 - Sum of Factorials from 1 to N
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-19
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

n = int(input ())

fact = 1
total = 0

for i in range (1, n + 1):
    fact = fact * i
    total = total + fact

print(total)
