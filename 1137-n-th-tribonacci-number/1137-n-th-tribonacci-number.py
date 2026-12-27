class Solution:
    def tribonacci(self, n: int) -> int:
        
        dp = {}

        def fn(n):

            if n in dp:
                return dp[n]

            if n == 0:
                return 0
            if n in (1,2):
                return 1

            dp[n] = fn(n-1) + fn(n-2) + fn(n-3)

            return dp[n]
        
        return fn(n)