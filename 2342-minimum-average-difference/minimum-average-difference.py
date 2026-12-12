class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        mi=float("inf")
        ans=-1
        total=sum(nums)
        n=len(nums)
        cursum=0
        for i,num in enumerate(nums):
            cursum+=num
            avg1=cursum//(i+1)
            right=total-cursum
            if n-(i+1)==0:
                avg2=0
            else:
                avg2=right//(n-(i+1))
            m=abs(avg1-avg2)
            if m<mi:
                ans=i
                mi=m
            
        return ans