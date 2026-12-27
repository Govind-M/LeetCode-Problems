class Solution:
    def rob(self, nums: list[int]) -> int:
        
        dp = {}

        n = len(nums)

        def fn(i):

            if i >=n :
                return 0
            
            if i in dp:
                return dp[i]

            rob = nums[i] + fn(i+2)
            skip = fn(i+1)

            dp[i] = max(rob,skip)

            return dp[i]
        
        return fn(0)