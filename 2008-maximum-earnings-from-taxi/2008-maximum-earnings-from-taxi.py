from bisect import bisect_left

class Solution:
    def maxTaxiEarnings(self, n: int, rides: list[list[int]]) -> int:

        dp = {}

        rides.sort()

        m = len(rides)

        starts = [ride[0] for ride in rides]

        def fn(i):

            if i >= m:
                return 0

            if i in dp:
                return dp[i]

            start, end, tip = rides[i]

            earning = end - start + tip

            j = bisect_left(starts, end)

            take = earning + fn(j)
            skip = fn(i + 1)

            dp[i] = max(take, skip)

            return dp[i]

        return fn(0)