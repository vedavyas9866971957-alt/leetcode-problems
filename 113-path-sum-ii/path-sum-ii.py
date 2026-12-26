# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        ans=[]
        def backtrack(node,cursum,path):
            if node is None:
                return 
            cursum+=node.val
            path.append(node.val)
            if not node.left and not node.right:
                if cursum==targetSum:
                    ans.append(path[:])
                path.pop()
                return
            backtrack(node.left,cursum,path)
            backtrack(node.right,cursum,path)
            path.pop()
        backtrack(root,0,[])
        return ans