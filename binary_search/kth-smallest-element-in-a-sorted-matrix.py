# LeetCode #378 (Medium): https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/

class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        """
        given n by n matrix
        given an integer k

        rows and cols of the matrix are in ascending order

        find the kth smallest node in sorted lorder (not the kth distinct element)


        solution runtime must be better n^2



        Input: matrix = 
        [1, 5, 9]
        [10,11,13],
        [12,13,15]], k = 8

        """
        l, r = matrix[0][0], matrix[-1][-1]
        n = len(matrix)

        def count_less(mid):
            row, col = n-1, 0
            count = 0

            while row >=0 and col < n:
                if matrix[row][col] <=mid:
                    count += row+1
                    col +=1
                else:
                    row -=1
            return count


        while l < r:
            mid = (l+r) //2
            count = count_less(mid)

            if count < k:
                l = mid+1
            else: 
                r = mid
        return l
