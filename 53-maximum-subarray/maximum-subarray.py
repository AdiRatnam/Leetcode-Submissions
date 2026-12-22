class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        bestend = nums[0]
        ans = nums[0]
        for i in range(1,len(nums)):
            v1 = bestend + nums[i]
            v2 = nums[i]
            bestend = max(v1,v2)
            ans = max(ans,bestend)

        return ans        