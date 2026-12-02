class Solution:
    def maxSubarrayLength(self, nums: List[int], k: int) -> int:
        
        left = 0

        maxLength = 0

        freq = {}

        for right in range(len(nums)):

            if nums[right] in freq:
                freq[nums[right]] += 1
            else:
                freq[nums[right]] = 1

            
            while freq[nums[right]] > k:

                freq[nums[left]] -= 1
                left += 1
            
            maxLength = max(maxLength, (right-left)+1)
        
        return maxLength
                