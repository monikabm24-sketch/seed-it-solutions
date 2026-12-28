"""
Problem: Q0.271 - Print Duplicate Characters in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

s = input().lower()
res = []

for ch in s:
    if ch != ' ' and s.count(ch) > 1 and ch not in res:
        res.append(ch)

print(" ".join(res))
