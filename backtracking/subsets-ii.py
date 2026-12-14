# LeetCode #90 (Medium): https://leetcode.com/problems/subsets-ii/
class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:

        res = []
        curr = []
        n = len(nums)
        nums.sort()
        def f(index):
            if index == n:
                res.append(curr[:])
                return
            
            # can either skip or take
            # for the skip need to skip until we reach a new number so we do not repeats
            curr.append(nums[index])
            f(index+1)
            curr.pop()
            while (index+1) < n and nums[index] == nums[index+1]:
                index +=1
            f(index+1)

        f(0)
        return res
