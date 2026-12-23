class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        maxend = minend = nums[0]
        ans = abs(nums[0])
        for i in range(1, len(nums)):
            maxend = max(nums[i], maxend + nums[i])
            minend = min(nums[i], minend + nums[i])
            ans = max(ans, abs(maxend), abs(minend))

        return ans
        