"""
Problem: Q0.278 - Reverse Odd Length Words in Sentence
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    words = input().split()

    for w in words:
        if len(w) % 2==1:
            print(w[::-1], end=" ")
        else:
            print(w, end=" ")
          

if __name__ == '__main__':
    main()
