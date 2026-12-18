class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
        import math
        low = 0
        high = 0
        res = math.inf
        n = len(nums)
        sum = 0 

        while (high<n):
            sum = sum + nums[high]

            while(sum >= target):
                wl = high - low + 1
                res = min(wl,res)
                sum = sum - nums[low]
                low+=1

            high+=1

        if res == math.inf:
            return 0
        else:
            return res

        