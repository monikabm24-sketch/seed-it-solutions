"""
Problem: Q0.76 - Consecutive Number Triangle Pattern
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-22
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    n=int(input())

    s=""
    for i in range(1,n+1):
        s += str(i)
        print(s)
  

if __name__ == '__main__':
    main()
