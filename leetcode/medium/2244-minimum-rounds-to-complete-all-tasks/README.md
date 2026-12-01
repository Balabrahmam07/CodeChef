# Minimum Rounds to Complete All Tasks

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given a  **0-indexed**  integer array `tasks`, where `tasks[i]` represents the difficulty level of a task. In each round, you can complete either 2 or 3 tasks of the  **same difficulty level**.

Return  *the  **minimum**  rounds required to complete all the tasks, or* `-1` *if it is not possible to complete all the tasks.* 

 

Original
Python3
 **Example 1:** 

```
Input: tasks = [2,2,3,3,2,4,4,4,4,4]
Output: 4
Explanation: To complete all the tasks, a possible plan is:
- In the first round, you complete 3 tasks of difficulty level 2. 
- In the second round, you complete 2 tasks of difficulty level 3. 
- In the third round, you complete 3 tasks of difficulty level 4. 
- In the fourth round, you complete 2 tasks of difficulty level 4.  
It can be shown that all the tasks cannot be completed in fewer than 4 rounds, so the answer is 4.

```

 **Example 2:** 

```
Input: tasks = [2,3,3]
Output: -1
Explanation: There is only 1 task of difficulty level 2, but in each round, you can only complete either 2 or 3 tasks of the same difficulty level. Hence, you cannot complete all the tasks, and the answer is -1.

```

 

 **Constraints:** 

- 1 <= tasks.length <= 105
- 1 <= tasks[i] <= 109

 

 **Note:**  This question is the same as 2870: Minimum Number of Operations to Make Array Empty.

## Solution

**Language:** Python  
**Runtime:** 82 ms (beats 12.57%)  
**Memory:** 34.8 MB (beats 45.53%)  
**Submitted:** 2026-12-01T07:32:31.982Z  

```py
class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        d = dict()
        for i in tasks:
            if i in d:
                d[i]+=1
            else:
                d[i] = 1
        min_rounds = 0

        for num, val in d.items():
            if val == 1:
                return -1

            while val>0:
                if val%3==0:
                    val-=3
                    min_rounds += 1
                else:
                    val-=2
                    min_rounds += 1
                
        return min_rounds

        

        
```

---

[View on LeetCode](https://leetcode.com/problems/minimum-rounds-to-complete-all-tasks/)