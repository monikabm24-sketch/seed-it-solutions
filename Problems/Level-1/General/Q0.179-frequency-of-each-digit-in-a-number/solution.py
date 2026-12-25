"""
Problem: Q0.179 - Frequency of Each Digit in a Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

def main():
    n = input().strip()
    for digit in "0123456789":
        print(f"{digit} : {n.count(digit)}")

if __name__ == "__main__":
    main()
