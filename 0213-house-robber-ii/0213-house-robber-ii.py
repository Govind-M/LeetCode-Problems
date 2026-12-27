class Solution:
    def rob(self, nums: list[int]) -> int:
        
        dp = {}

        n = len(nums)

        if n == 1:
            return nums[0]

        def fn(i,end):

            if i >= end:
                return 0
            
            if (i,end) in dp:
                return dp[(i,end)]

            rob = nums[i] + fn(i+2, end)
            skip = fn(i+1,end)

            dp[(i,end)] = max(rob,skip)

            return dp[(i,end)]
        
        exclude_last = fn(0,n-1)
        exclude_first = fn(1,n)

        return max(exclude_last,exclude_first)