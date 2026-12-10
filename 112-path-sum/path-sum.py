# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        def backtrack(node, cursum):
            if node is None:
                return False
            
            cursum += node.val
            
            # Check if we are at a leaf node
            if not node.left and not node.right:
                return cursum == targetSum
            
            # Return True if either the left or right subtree has a valid path
            return backtrack(node.left, cursum) or backtrack(node.right, cursum)
            
        return backtrack(root, 0)

            