# LeetCode #2187 (Medium): https://leetcode.com/problems/minimum-time-to-complete-trips/

class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        """
        given an array time which denotes the time taken by th eith bus to complete one trip
        givn total trips which is the number of trips all buses should make int toal. 

        each bus operate independent form other buses 
        
        return min time for all buses to complete totoal trips


        solution
        - binary search on the problem space
        """
        l, r = 1, min(time) * totalTrips

        while l < r:
            test_time = (l+r) //2
            count = 0
            for t in time:
                if t > test_time:
                    continue
                count += test_time //t
            if count < totalTrips:
                l = test_time+1
            else:
                r = test_time
                
        return l
