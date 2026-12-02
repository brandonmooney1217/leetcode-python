# LeetCode #462 (Medium): https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/

class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        n = len(nums)
        nums.sort()
        res = float('inf')

        prefix = [0]
        for num in nums:
            prefix.append(num + prefix[-1])

        for i in range(n):
            num = nums[i]

            left_sum = num * (i+1)
            right_sum = num * (n-i)

            prefix_left = prefix[i+1]
            prefix_right = prefix[-1] - prefix[i]

            total = (left_sum - prefix_left) + (prefix_right - right_sum)
            res = min(res, total)

        return res
