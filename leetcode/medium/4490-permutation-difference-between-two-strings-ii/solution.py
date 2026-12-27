class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        s1 = []
        t1 = []
        for i, st in enumerate(s):
            s1.append([st, i])
        for j, st1 in enumerate(t):
            t1.append([st1, j])
        s1.sort()
        t1.sort()
        
        cost = 0
        for k in range(len(s)):
            cost += abs(s1[k][1] - t1[k][1])
        return cost