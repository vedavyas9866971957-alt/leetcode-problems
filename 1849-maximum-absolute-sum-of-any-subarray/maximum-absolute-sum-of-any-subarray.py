class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        ma=nums[0]
        mi=ma
        curmi=0
        curma=0
        for n in nums:
            curmi=min(curmi+n,n)
            mi=min(curmi,mi)

            curma=max(curma+n,n)
            ma=max(curma,ma)

        return max(ma,abs(mi))

