# LeetCode #1268 (Medium): https://leetcode.com/problems/search-suggestions-system/

class TrieNode:
    def __init__(self):
        self.children = {}
        self.leaf = False
        self.words = []
    
class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def add(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            if len(node.words) < 3:
                node.words.append(word)

        node.leaf = True
    
    def search(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


class Solution:
    def suggestedProducts(self, products: list[str], searchWord: str) -> list[list[str]]:
        products.sort()
        trie = Trie()
        for p in products:
            trie.add(p)
        
        res = []
        node = trie.root

        for char in searchWord:
            if node and char in node.children:
                node = node.children[char]
                res.append(node.words)

            else:
                node = None
                res.append([])
        return res



        
        """
        given an array of strings called products
        given a searchword

        goal is to design system that suggests three rpdocts names after each char if searchword is styped.
        only return backj products with common prefix as search word. if more than three comeback then choose 
        3 lexographicallly miniumums

        return list of all suggeste

        ==

        need to use trie
        """
