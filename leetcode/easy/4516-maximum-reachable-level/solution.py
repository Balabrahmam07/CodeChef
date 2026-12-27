class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        current_time = 0
        while x < 100:
            cost = fastRate if x < 70 else slowRate
            if current_time + cost > t:
                break
            current_time += cost
            x += 1
        return x
            