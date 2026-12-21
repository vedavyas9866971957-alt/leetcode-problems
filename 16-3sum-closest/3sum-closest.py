import bisect

class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        ans = float('inf')
        nums.sort()
        n = len(nums)
        
        for i in range(n - 2):
            for j in range(i + 1, n - 1):
                su = nums[i] + nums[j]
                sear = target - su
                
                # Search directly in nums starting from index j + 1 (no slicing)
                k = bisect.bisect_left(nums, sear, lo=j + 1)
                
                close = float('inf')
                # Check the element at insertion point k
                if k < n:
                    close = sear - nums[k]
                # Check the element just before insertion point k (must be > j)
                if k - 1 > j:
                    if abs(close) > abs(sear - nums[k - 1]):
                        close = sear - nums[k - 1]
                        
                curr_sum = target - close
                if abs(close) < abs(target - ans):
                    ans = curr_sum
                    
        return ans
