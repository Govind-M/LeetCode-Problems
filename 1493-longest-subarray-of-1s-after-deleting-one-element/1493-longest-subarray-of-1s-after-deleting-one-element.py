class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
        left = 0
        zeroCount = 0
        longest = 0


        for right in range(len(nums)):

            if nums[right] == 0:
                zeroCount += 1

            while zeroCount > 1:

                if nums[left] == 0:
                    zeroCount -= 1
                
                left += 1

            longest = max(longest, right-left)

        
        return longest
