# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        self.ans=0
        def backtrack(node,hashmap,cursum):
            if node is None:
                return
            cursum+=node.val
            if cursum-targetSum in hashmap:
                self.ans+=hashmap[cursum-targetSum]

            hashmap[cursum]=hashmap.get(cursum,0)+1
            backtrack(node.left,hashmap,cursum)
            backtrack(node.right,hashmap,cursum)
            hashmap[cursum]-=1
            if hashmap[cursum]==0:
                del hashmap[cursum]
        backtrack(root,{0:1},0)
        return self.ans