class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        res = [-1]*len(nums)
        s = []
        for i in range(len(nums)-2, -1, -1):
            s.append(nums[i])
        
        for i in range(len(nums)-1, -1, -1):
            while( (len(s)!=0) and (s[-1]<=nums[i]) ):
                s.pop()

            if len(s)!=0:
                res[i] = s[-1]
            s.append(nums[i])
        return res