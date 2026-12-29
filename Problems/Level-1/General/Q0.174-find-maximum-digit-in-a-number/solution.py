"""
Problem: Q0.174 - Find Maximum Digit in a Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

n=input()
max_digit=0
for i in n:
  if int(i)>max_digit:
    max_digit=int(i)

print (max_digit)
