"""
Problem: Q0.17 - Octal or Hexadecimal to Decimal
Category: Math
Difficulty: Beginner
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-18
Language: python
"""

s = input(). strip()
if s.lower().startswith("0x"):
  print(int(s, 16))
elif s.startswith("0") and len(s) > 1:
  print(int(s, 8))
else:
  print(int(s))
