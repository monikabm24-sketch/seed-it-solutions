"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

import sys

data = list(map(int, sys.stdin.read().split()))

n = data[0]
arr = data[1:n+1]

count = 1
max_so_far = arr[0]
for i in range(1, n):
    if arr[i] > max_so_far:
        count += 1
        max_so_far = arr[i]

print(count)
