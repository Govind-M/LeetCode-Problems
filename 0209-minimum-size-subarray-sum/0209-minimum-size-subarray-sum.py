class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
        left = 0

        minLength = float("inf")

        currSum = 0

        for right in range(len(nums)):

            currSum += nums[right]

            while currSum >= target:
                minLength = min(minLength, (right-left) + 1)
                currSum -= nums[left]

                left +=1

        
        return minLength if minLength != float("inf") else 0


