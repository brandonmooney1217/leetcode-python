# LeetCode #1292 (Medium): https://leetcode.com/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold/

class Solution:
    def maxSideLength(self, mat: list[list[int]], threshold: int) -> int:

        """
        [1,1,3,2,4,3,2],
        [1,1,3,2,4,3,2],
        [1,1,3,2,4,3,2]

       [0, 0, 0, 0, 0, 0, 0, 0],
       [0, 1, 2, 5, 7, 11, 14, 16], 
       [0, 2, 4, 10, 14, 22, 28, 32], 
       [0, 3, 6, 15, 21, 33, 42, 48]

       [10,10,10,10,10,10],
       [10,10,10,10,1,1],
       [10,10,10,10,1,1]]


       [0, 0, 0, 0, 0, 0, 0], 
       [0, 10, 20, 30, 40, 50, 60], 
       [0, 20, 40, 60, 80, 91, 102], 
       [0, 30, 60, 90, 120, 132, 144]]

        """
        rows, cols = len(mat), len(mat[0])

        dp = [[0 for _ in range(cols+1)] for _ in range(rows+1)]

        for i in range(1, rows+1): 
            for j in range(1, cols+1):
                dp[i][j] = dp[i-1][j] + dp[i][j-1] + mat[i-1][j-1] - dp[i-1][j-1]
        res = 0

        for i in range(1, rows+1):
            for j in range(1, cols+1):
                size = res + 1
                if (i-size) < 0 or (j-size) < 0:
                    continue
                
                sm = dp[i][j] - dp[i][j-size] - dp[i-size][j] + dp[i-size][j-size]
                if sm <= threshold:
                    res = max(res, size)
        return res
