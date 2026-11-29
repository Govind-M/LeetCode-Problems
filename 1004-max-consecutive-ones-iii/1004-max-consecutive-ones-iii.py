class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        
        left = 0
        currCount = 0
        maxCount = 0
        zeroCount = 0

        for right in range(len(nums)):

            # if nums[right] == 1:
            #     currCount += 1
            
            if nums[right] == 0:
                zeroCount +=1

            while zeroCount > k:

                # if nums[left] == 1:
                #     currCount -= 1

                if nums[left] == 0:
                    zeroCount -= 1

                left += 1

            maxCount = max(maxCount, (right-left) + 1)

        return maxCount