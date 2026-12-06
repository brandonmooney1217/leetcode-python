# LeetCode #1552 (Medium): https://leetcode.com/problems/magnetic-force-between-two-balls/

class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        """
        - given n baskets
        - given position array, which shows the positions of the basekts
        - given m balls 
        - the force between balls x and y is abs(x-y)
        - the goal is to distribute the balls over pos such that the min magnetic force between any two balls i max
        - n can be 10^5 length
        - m always greater than and less than n


        - need to sort the array first
        """
        position.sort()
        l, r = 1, position[-1]-position[0]
        
        while l < r:
            mid = (l+r+1) //2
            prev = position[0]
            count = 1

            for i in range(1, len(position)):
                if position[i] - prev >= mid:
                    count +=1
                    prev = position[i]
            if count >= m:
                l = mid
            else:
                r = mid-1
        return l
