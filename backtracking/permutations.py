# LeetCode #46 (Medium): https://leetcode.com/problems/permutations/
class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        used = [False] * n
        res = []


        def f(curr):
            if len(curr) == n:
                res.append(curr[:])
                return
            
            for i in range(n):
                if used[i]:
                    continue
                
                used[i] = True
                curr.append(nums[i])
                f(curr)
                curr.pop()
                used[i] = False
        f([])
        return res
