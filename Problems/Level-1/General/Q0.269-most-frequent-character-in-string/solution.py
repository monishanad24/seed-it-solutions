"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

sentance= input()
max_count=0
max_char=""
for i in sentance:
  count = sentance.count(i)

  if i !=" " and count> max_count:
    max_count=count
    max_char=i

print(max_char+":"+str(max_count))
