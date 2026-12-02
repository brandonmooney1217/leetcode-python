# LeetCode #1685 (Medium): https://leetcode.com/problems/sum-of-absolute-differences-in-a-sorted-array/
from typing import List

class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n

        prefix = [0]
        for num in nums:
            prefix.append(num + prefix[-1])

        for i in range(n):
            count = 0

            left_sum = nums[i] * (i+1)
            right_sum = nums[i] * (n-i-1)

            prefix_left = prefix[i+1]
            prefix_right = prefix[-1] - prefix[i+1]

            count += left_sum - prefix_left
            count += prefix_right - right_sum

            res[i] = count
        return res
