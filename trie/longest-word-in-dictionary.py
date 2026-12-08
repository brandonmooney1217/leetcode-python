# LeetCode #720 (Medium): https://leetcode.com/problems/longest-word-in-dictionary/

class TrieNode:
    def __init__(self):
        self.children = {}
        self.leaf = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.leaf = True
    
    def startsWith(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.leaf


class Solution:
    def longestWord(self, words: list[str]) -> str:
        words.sort()
        res = ""

        trie = Trie()
        trie.root.leaf = True
        for word in words:
            
            if trie.startsWith(word[:-1]):
                trie.insert(word)
                length = len(word)
                if length > len(res):
                    res = word
        return res

        """
        given aerr of words
        we can build words one char at a tie using other words

        need to use a trie
        need to sort the words in ascneding order by size of word, then add to trie

        iterate through each word
        for each word, check if word[:-1] prrefix in the trie,
            if so, then add word

            otherwise dont add word
        """
