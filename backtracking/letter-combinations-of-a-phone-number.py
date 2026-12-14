# LeetCode #17 (Medium): https://leetcode.com/problems/letter-combinations-of-a-phone-number/
import collections

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        dct = collections.defaultdict(list)
        index = 0
        for num in range(2, 10):
            length = 4 if num == 7 or num == 9 else 3
            for _ in range(length):
                dct[num].append(index)
                index +=1

        n = len(digits)
        res, curr = [], []
        def f(index):
            if index == n:
                res.append("".join(curr[:]))
                return
            
            curr_num = int(digits[index])
            for val in dct[curr_num]:
                char = chr(ord("a") + val)
                curr.append(char)
                f(index+1)
                curr.pop()


        f(0)
        return res
