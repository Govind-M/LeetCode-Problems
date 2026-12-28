class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        
        points = [0] * (max(nums) + 1)

        for num in nums:
            points[num] += num

        n = len(points)

        dp = {}

        def fn(i):

            if i >= n:
                return 0
            
            if i in dp:
                return dp[i]

            earn = points[i] + fn(i+2)
            skip = fn(i+1)

            dp[i] = max(earn,skip)

            return dp[i]

        return fn(0)