class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        first = float("-inf")
        second = float("-inf")
        third = float("-inf")
        temp1 = 0
        temp2 = 0

        for i in range(len(nums)):

            if nums[i] == first or nums[i] == second or nums[i] == third:
                continue
            elif nums[i] > first:
                temp1 = first
                temp2 = second
                first = nums[i]
                second = temp1
                third = temp2
            elif nums[i] > second:
                temp1 = second
                second = nums[i]
                third = temp1
            elif nums[i] > third:
                third = nums[i]

        if  third == float("-inf"):
            return first
        else:
            return third