class Solution:
    def countHousePlacements(self, n: int) -> int:
        
        dp = {}

        mod = 10 ** 9 + 7

        def fn(i):

            if i >= n:
                return 1

            if i in dp:
                return dp[i]

            place = fn(i+2)
            skip = fn(i+1)

            dp[i] = (place + skip) % mod

            return dp[i]
        
        ways = fn(0)

        return (ways * ways) % mod