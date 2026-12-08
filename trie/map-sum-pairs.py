# LeetCode #677 (Medium): https://leetcode.com/problems/map-sum-pairs/

class Node:
    def __init__(self):
        self.sm = 0
        self.children = {}
class MapSum:

    def __init__(self):
        self.root = Node()
        self.vals = {}
        

    def insert(self, key: str, val: int) -> None:
        node = self.root
        delta = val - self.vals.get(key, 0)
        self.vals[key] = val

        for char in key:
            if char not in node.children:
                node.children[char] = Node()
            node = node.children[char]
            node.sm += delta
    

    def sum(self, prefix: str) -> int:
        
        node = self.root
        for char in prefix:
            if char not in node.children:
                return 0
            node = node.children[char]
        
        return node.sm

# Your MapSum object will be instantiated and called as such:
# obj = MapSum()
# obj.insert(key,val)
# param_2 = obj.sum(prefix)
