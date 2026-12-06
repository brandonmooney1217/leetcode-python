# LeetCode #2226 (Medium): https://leetcode.com/problems/maximum-candies-allocated-to-k-children/

class Solution:
    def maximumCandies(self, candies: list[int], k: int) -> int:
        """
        given array candies, candies[i] means number of candies at that pos
        we are allowed to divide a single pile into sub piles
        cannot combine piles together

        given an integer k, which means k children that we need to distrib candy to

        return max number of candies that each child can get


        ===

        if the sum of candies is less than number of children then return 0.
            - there are more childrern than there are candies

        answer falls between 1 and sum candies
        """
        sm = sum(candies)
        if sm < k:
            return 0
        if k == 1 and len(candies) == 1:
            return candies[0]
        
        l, r = 1, sm

        while l < r:
            mid = (l+r) //2

            kid_count = 0

            for c in candies:
                kid_count += c //mid

            if kid_count >= k:
                l = mid+1
            else:
                r = mid
        return l-1
