class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        n = len(nums)
        seen = {}

        for i in range(n):
            if target-nums[i] in seen:
                return [i,seen[target-nums[i]]]
            elif nums[i] not in seen:
                seen[nums[i]] = i
            

        return []