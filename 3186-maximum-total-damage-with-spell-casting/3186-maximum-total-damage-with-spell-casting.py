class Solution:
    def maximumTotalDamage(self, power: List[int]) -> int:
        
        damage = {}

        for num in power:
            if num in damage:
                damage[num] += num
            else:
                damage[num] = num

        
        values = sorted(damage)

        n = len(values)

        dp = {}

        def fn(i):

            if i >= n:
                return 0
            
            if i in dp:
                return dp[i]

            
            j = i+1

            while j<n and values[j] <= values[i] + 2:
                j += 1

            cast = damage[values[i]] + fn(j)
            skip = fn(i+1)

            dp[i] = max(cast,skip)

            return dp[i]

        return fn(0)
    