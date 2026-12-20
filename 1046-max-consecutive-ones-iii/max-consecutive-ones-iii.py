class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:

        low = 0
        high = 0
        zerocount = 0
        max_len = 0

        while high < len(nums):
            if nums[high] == 0:
                zerocount += 1

            while zerocount > k:
                if nums[low] == 0:
                    zerocount -= 1
                low +=1

            max_len = max(max_len, high - low + 1)
            high += 1

        return max_len
