# LeetCode #211 (Medium): https://leetcode.com/problems/design-add-and-search-words-data-structure/

class Node:
    def __init__(self):
        self.children = {}
        self.leaf = False
class WordDictionary:
    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = Node()
            node = node.children[char]
        node.leaf = True
        
    def search(self, word: str) -> bool:
        def search2(word, node):
            for i in range(len(word)):
                char = word[i]
                if char == ".":
                    for child in node.children.keys():
                        if search2(word[i+1:], node.children[child]):
                            return True
                    return False
                else:
                    if char not in node.children:
                        return False

                    node = node.children[char]
            return node.leaf
        return search2(word, self.root)

    
            


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
