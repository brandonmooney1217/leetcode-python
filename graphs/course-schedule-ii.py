# LeetCode #210 (Medium): https://leetcode.com/problems/course-schedule-ii/
import collections

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        """
        top sort
            - ordering of nodes in a DAG such that for every edge u > v, u comes before v in th eordering
            - only works on a DAG
        """

        indegree = [0] * numCourses
        graph = collections.defaultdict(list)

        for course, pre in prerequisites:
            indegree[course] +=1
            graph[pre].append(course)
        
        res = []
        seen = 0

        queue = collections.deque()
        for index, val in enumerate(indegree):
            if val == 0:
                queue.append(index)

        while queue: 
            curr = queue.popleft()
            res.append(curr)
            seen +=1

            for nei in graph[curr]:
                indegree[nei] -=1
                if indegree[nei] == 0:
                    queue.append(nei)

        return res if seen == numCourses else []
