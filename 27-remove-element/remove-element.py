class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        l=0
        r=0
        while(r<len(nums)):
            if nums[r]!=val:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
            r+=1

        while(len(nums)!=0 and nums[-1]==val):
            nums.pop()