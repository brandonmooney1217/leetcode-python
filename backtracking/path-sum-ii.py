# LeetCode #113 (Medium): https://leetcode.com/problems/path-sum-ii/
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        """
        given binary ttree
        return all root to lead noes where the sum along the path is equal to target sum


        return list of values not the nodes
        """
        if not root:
            return []
        res = []
        curr = [root.val]

        def f(node, sm):
            if not node:
                return 0
            elif not node.left and not node.right:
                if sm == 0:
                    res.append(curr[:])
                return
            else:
                if node.left:
                    curr.append(node.left.val)
                    f(node.left, sm-node.left.val)
                    curr.pop()
                if node.right:
                    curr.append(node.right.val)
                    f(node.right, sm-node.right.val)
                    curr.pop()


        f(root, targetSum-root.val)
        return res
