"""
Problem: Q0.323 - Top K Frequent Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-30
Language: python
"""

n=int(input())
a=list(map(int,input(). split ()))
k=int(input())
for i in range(k):
  max_count=0
  max_num=0

  for j in a:
    count=a.count(j)

    if count>max_count:
      max_count=count
      max_num=j

  print(max_num,end=" ")
  a=[x for x in a if x != max_num]
