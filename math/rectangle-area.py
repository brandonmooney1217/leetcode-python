# LeetCode #223 (Medium): https://leetcode.com/problems/rectangle-area/

class Solution:
    def computeArea(self, ax1: int, ay1: int, ax2: int, ay2: int, bx1: int, by1: int, bx2: int, by2: int) -> int:
        a_area = (ay2-ay1) * (ax2-ax1)
        b_area = (by2-by1) * (bx2-bx1)
        total = a_area + b_area
        if ax2 <= bx1 or ax1>=bx2 or ay2 <= by1 or ay1 >= by2:
            return total

        width = min(ax2, bx2) - max(ax1, bx1)
        height = min(ay2, by2) - max(ay1, by1)


        return total - (width * height)
