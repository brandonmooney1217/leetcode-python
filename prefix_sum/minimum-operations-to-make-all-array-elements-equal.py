# LeetCode #2602 (Medium): https://leetcode.com/problems/minimum-operations-to-make-all-array-elements-equal/
from typing import List

class Solution:
    def minOperations(self, nums: List[int], queries: List[int]) -> List[int]:

        m = len(queries)
        res = [0] * m
        prefix = [0]
        nums.sort()
        for num in nums:
            prefix.append(num + prefix[-1])

        for i in range(m):
            q = queries[i]
            sm = 0
            l, r = 0, len(nums)

            while l < r:
                mid = (l+r) //2

                if q <= nums[mid]:
                    r = mid
                else:
                    l = mid+1
            left_sum = l * q
            right_sum = (len(nums)-l) * q

            prefix_left = prefix[l]
            prefix_right = prefix[-1] - prefix[l]

            sm += (left_sum - prefix_left)
            sm += (prefix_right - right_sum)
            res[i] = sm

        return res
