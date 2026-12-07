# LeetCode #648 (Medium): https://leetcode.com/problems/replace-words/

class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.isEnd = True


    def search(self, word):
        return None

    def startsWith(self, word):
        return None

    def shortestRoot(self, word):
        node = self.root

        for i in range(len(word)):
            char = word[i]
            if char not in node.children:
                return word
            node = node.children[char]
            if node.isEnd:
                return word[0:i+1]
        return word
    

        


class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        """        seen = set(dictionary)

        arr = sentence.split(" ")
        print(arr)
        res = []

        for word in arr:
            found = False
            found_word = ""
            for i in range(len(word)):
                prefix = word[0:i]
                if prefix in seen:
                    found = True
                    found_word = prefix
                    break
            if found:
                res.append(found_word)
            else:
                res.append(word)
        return " ".join(res)"""

        trie = Trie()

        for word in dictionary:
            trie.insert(word)
        
        res = []
        arr = sentence.split(" ")

        for word in arr:
            replace = trie.shortestRoot(word)
            res.append(replace)
        return " ".join(res)
