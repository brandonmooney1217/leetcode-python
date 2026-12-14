# LeetCode #78 (Medium): https://leetcode.com/problems/subsets/
class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        curr = []
        n = len(nums)

        def f(index):
            if index == n:
                res.append(curr[:])
                return

            # take
            curr.append(nums[index])
            f(index+1)
            curr.pop()

            # skip
            f(index+1)

        f(0)
        return res
