"""
Problem: Q0.18 - Format Float with Variable Precision
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

a , b= input().split()
print(f"{float (a):.{int(b)}f}")
