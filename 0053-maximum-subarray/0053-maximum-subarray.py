class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        
        currSum = 0
        maxSum = float("-inf")

        for i in range(len(nums)):

            if currSum <0:
                currSum = 0
            
            currSum += nums[i]

            maxSum = max(maxSum, currSum)

        return maxSum