# LeetCode #878 (Hard): https://leetcode.com/problems/nth-magical-number/
import math
class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        """
        - number magical if divisible by a or b
        - return the nth magical number


        """
        l, r = 1, min(a, b) * n
        lcm = (a*b) // math.gcd(a, b)

        while l < r:
            mid = (l+r) //2
            count = mid //a + mid //b - mid//lcm

            if count < n:
                l = mid+1
            else:
                r = mid
        return l % (10**9 + 7)
