class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        minend = nums[0]
        maxend = nums[0]
        ans = nums[0]
        for i in range(1, len(nums)):
            v1 = nums[i]
            v2 = maxend*nums[i]
            v3 = minend*nums[i]
            maxend = max(v1, max(v2,v3))
            minend = min(v1, min(v2,v3))
            ans = max(ans, max(maxend,minend))

        return ans        