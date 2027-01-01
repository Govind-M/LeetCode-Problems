class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        
        dp = {}

        n = len(stones)

        total = sum(stones)
        target = total // 2

        def fn(i, remaining):

            if i >=n or remaining == 0:
                return 0
            
            if (i,remaining) in dp:
                return dp[(i,remaining)]

            
            take = 0

            if i<n and stones[i] <= remaining:
                take = stones[i] + fn(i+1, remaining-stones[i])

            skip = fn(i+1, remaining)

            dp[(i,remaining)] = max(take,skip)

            return dp[(i,remaining)]
        
        group1 = fn(0,target)

        group2 = total - group1

        return group2-group1