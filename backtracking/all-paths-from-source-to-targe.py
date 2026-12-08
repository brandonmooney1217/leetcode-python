# LeetCode #797 (Medium): https://leetcode.com/problems/all-paths-from-source-to-target/
class Solution:
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        """
        given a DAG
        nodes labeled from 0 to n-1
        find all possible routes from 0 to n-1 and return them in an arrya
        """
        n = len(graph)
        res = []
        curr = []
        if not graph:
            return []

        def dfs(node):
        
            curr.append(node)
            for nei in graph[node]:
                
                if nei == n-1:
                    curr.append(nei)
                    res.append(curr[:])
                    curr.pop()
                else:
                    dfs(nei)
            curr.pop()

        dfs(0)
        return res
