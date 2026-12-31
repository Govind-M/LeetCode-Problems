from bisect import bisect_right
from typing import List

class Solution:
    def maximizeTheProfit(self, n: int, offers: List[List[int]]) -> int:

        dp = {}

        offers.sort()

        m = len(offers)

        starts = [offer[0] for offer in offers]

        def fn(i):

            if i >= m:
                return 0

            if i in dp:
                return dp[i]

            start, end, gold = offers[i]

            j = bisect_right(starts, end)

            sell = gold + fn(j)
            skip = fn(i + 1)

            dp[i] = max(sell, skip)

            return dp[i]

        return fn(0)