"""
Problem: Q0.321 - Valid Anagram
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-31
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    s = input()
    t = input()

    if sorted(s) == sorted(t):
        print("true")
    else:
        print("false")

if __name__ == '__main__':
    main()
