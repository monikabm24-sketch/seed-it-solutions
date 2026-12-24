"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-24
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    s = input()

    max_char = ''
    max_count = 0

    for char in s:
        if char != ' ':
            count = s.count(char)
            if count > max_count:
               max_count = count
               max_char = char

    print(f"{max_char}:{max_count}")
      

if __name__ == '__main__':
    main()
