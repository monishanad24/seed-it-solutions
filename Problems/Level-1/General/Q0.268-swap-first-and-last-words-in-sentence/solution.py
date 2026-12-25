"""
Problem: Q0.268 - Swap First and Last Words in Sentence
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

sentance =input ()
words =sentance.split()

if len(words) > 1:
  words[0], words[-1]=words[-1], words[0]

print(" ".join(words))
