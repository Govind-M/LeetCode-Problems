class Solution:
    def canPartition(self, nums: list[int]) -> bool:

        dp = {}

        n = len(nums)
        total = sum(nums)

        if total % 2 != 0:
            return False

        target = total // 2

        def fn(i, remaining):

            if remaining == 0:
                return True

            if i >= n:
                return False

            if (i, remaining) in dp:
                return dp[(i, remaining)]

            take = False

            if nums[i] <= remaining:
                take = fn(i + 1, remaining - nums[i])

            dp[(i, remaining)] = take or fn(i + 1, remaining)

            return dp[(i, remaining)]

        return fn(0, target)