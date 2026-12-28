"""
Problem: Q0.279 - Check Anagram Strings
Category: Strings
Difficulty: Beginner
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
  a = input()
  b = input()
  if (sorted(a)==sorted(b)):
     print("Yes")
  else:
     print("No")

if __name__ == '__main__':
    main()
