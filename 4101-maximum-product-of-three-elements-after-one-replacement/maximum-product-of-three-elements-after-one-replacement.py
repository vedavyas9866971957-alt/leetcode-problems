class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        f=0
        s=0
        for i in nums:
            if abs(i)>=f:
                s=abs(f)
                f=abs(i)
            elif abs(i)>s:
                s=abs(i)
        return abs(f*s*10**5)
        