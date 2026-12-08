# LeetCode #212 (Hard): https://leetcode.com/problems/word-search-ii/

class Node:
    def __init__(self):
        self.children = {}
        self.leaf = False
    
class Trie:
    def __init__(self):
        self.root = Node()

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = Node()
            node = node.children[char]
        node.leaf = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.leaf

    def prefix(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return True
class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        seen = set()
        directions = [[0,1], [1,0], [-1,0], [0,-1]]
        trie = Trie()
        node = trie.root
        res = []

        def dfs(r, c, parent, curr):
            if r not in range(rows) or c not in range(cols):
                return
            if (r, c) in seen:
                return
            
            char = board[r][c]
            if char not in parent.children:
                return
            
            node = parent.children[char]
            curr.append(char)
            seen.add((r,c))

            if node.leaf:
                res.append("".join(curr))
                node.leaf = False


            for dr, dc in directions:
                dfs(r+dr, c+dc, node, curr)
            seen.remove((r,c))
            curr.pop()
            if not node.children and not node.leaf:
                del parent.children[char]

        for word in words:
            trie.insert(word)

        rows, cols = len(board), len(board[0])
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, node, [])

        
        return res
