# LeetCode #1283 (Medium): https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/
import math

class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        """
        given an integer array nums
        given integer threshold

        need to choose an int divisor , which will be used to divide all numbers ion nums and then sum that result

        goal is to find the smallest divisor such that result less than or equal to threshold


        ===

        binary search on space
        - need to find the first value that meets criteria

        """

        l, r = 1, sum(nums)

        while l < r:
            divisor = (l+r) //2
            result = 0
            for num in nums:
                result += math.ceil(num/divisor)
            
            if result > threshold:
                l = divisor + 1
            else:
                r = divisor

        return l
