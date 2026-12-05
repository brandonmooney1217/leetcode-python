# LeetCode #1857 (Hard): https://leetcode.com/problems/largest-color-value-in-a-directed-graph/
import collections

class Solution:
    def largestPathValue(self, colors: str, edges: list[list[int]]) -> int:
        """
        problem
        - given a Directed graph of n colored nodes with m edged
        - nodes labeled from 0 n-1
        - given string of size n called colors where color[i] is color of ith node; colors can be a through z
        - given 2d array of edges in trhe graph

        - goal is to find the color value, which is the number of nodes in a path colored trhe most frequrently
        - return -1 if there is a cycle in the graph

        ===

        solution
        - cycle in the graph and ordering of nodes likely mean top sort
        - top sort is ordering of nodes in DAG such that if there is an edge from node a to node b, then a appear before  b in ordering

        - since the colors of the nodes are a-z, we are limted to just 26 colors

        """
        res = -1
        n = len(colors)
        indegree = [0] * n
        dct = collections.defaultdict(list)

        color_count = [[0 for _ in range(26)] for _ in range(n)]
        seen = 0
        for s, d in edges:
            indegree[d] +=1
            dct[s].append(d)

        
        queue = collections.deque()
        for index, val in enumerate(indegree):
            if val == 0:
                color = colors[index]
                tmp = ord(color)-ord("a")
                color_count[index][tmp] +=1
                queue.append(index)
        
        while queue:
            curr_node = queue.popleft()
            seen +=1
            print(curr_node)

            for nei in dct[curr_node]:
                for i in range(26):
                    tmp_color = ord(colors[nei]) - ord("a")
                    if tmp_color == i:
                        color_count[nei][i] = max(color_count[nei][i], color_count[curr_node][i] + 1)
                    else:
                        color_count[nei][i] = max(color_count[nei][i], color_count[curr_node][i])
                indegree[nei] -=1
                if indegree[nei] == 0:
                    queue.append(nei)
        print(color_count)


        """
        0
        1
        2
        3
        4
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 
        [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 
        [2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 
        [2, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], 
        [3, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]
                """
            
        if seen < n:
            return -1
        
        for val in color_count:
            res = max(res, max(val))
        return res
