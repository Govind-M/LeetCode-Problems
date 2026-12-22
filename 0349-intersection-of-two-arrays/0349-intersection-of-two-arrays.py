class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
        numSet = set(nums1)
        result = set()

        for num in nums2:
            if num in numSet:
                result.add(num)

        return list(result)