"""
Problem: Q0.271 - Print Duplicate Characters in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-28
Language: python
"""

s=input().lower()
for i in range(len(s)):
  if s[i] !=" "and s.count(s[i])>1:
    if s.index(s[i]) == i:
      print(s[i], end=" ")
