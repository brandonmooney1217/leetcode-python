# LeetCode #149 (Hard): https://leetcode.com/problems/max-points-on-a-line/
from math import gcd
class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        res = 1
        n = len(points)

        for i in range(n):
            seen = collections.defaultdict(int)
            x1, y1 = points[i]

            for j in range(i+1, n):
                dx, dy = points[j][0] - x1, points[j][1] - y1
                g = gcd(dx, dy)
                dx //=g
                dy //=g

                if dx < 0 or (dx == 0 and dy < 0):
                    dx, dy = -dx, -dy

                seen[(dx, dy)]+=1
                res = max(res, seen[(dx, dy)] + 1)


        return res
