# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        n=len(nums)
        if n==0:
            return None
        
        mval=nums[n//2]
        
        head=TreeNode(mval)
        left=self.sortedArrayToBST(nums[:n//2])
        right=self.sortedArrayToBST(nums[(n//2)+1:])
        head.left=left
        head.right=right
        return head