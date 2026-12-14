# LeetCode #77 (Medium): https://leetcode.com/problems/combinations/
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:

        res = []
        curr = []

        def f(index):
            if len(curr) == k:
                res.append(curr[:])
                return 
            
            for i in range(index, n+1):
                curr.append(i)
                f(i+1)
                curr.pop()

        f(1)
        return res
