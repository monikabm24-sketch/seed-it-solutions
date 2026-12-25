"""
Problem: Q0.183 - Swap Halves of Phone Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    phone = input().strip()
    if len(phone) == 12:
        phone = phone[2:]
    first_half = phone[:5]
    second_half = phone[5:]
    print(second_half + first_half)
      
  

if __name__ == '__main__':
    main()
