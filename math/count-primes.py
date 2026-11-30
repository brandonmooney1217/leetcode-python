# LeetCode #204 (Medium): https://leetcode.com/problems/count-primes/

class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 1:
            return 0
        dp = [True] * (n)
        dp[0] = False
        dp[1] = False

        for i in range(2, n):
            if not dp[i]:
                continue

            for j in range(i**2, n, i):
                dp[j] = False
        return sum(dp)
