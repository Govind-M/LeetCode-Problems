# class Solution:
#     def thirdMax(self, nums: list[int]) -> int:
#         first = float("-inf")
#         second = float("-inf")
#         third = float("-inf")
#         temp1 = 0
#         temp2 = 0

#         for i in range(len(nums)):

#             if nums[i] == first or nums[i] == second or nums[i] == third:
#                 continue
#             elif nums[i] > first:
#                 temp1 = first
#                 temp2 = second
#                 first = nums[i]
#                 second = temp1
#                 third = temp2
#             elif nums[i] > second:
#                 temp1 = second
#                 second = nums[i]
#                 third = temp1
#             elif nums[i] > third:
#                 third = nums[i]

#         if  third == float("-inf"):
#             return first
#         else:
#             return third



class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        top = set()

        for i in range(len(nums)):
            top.add(nums[i])

            while len(top) > 3:
                top.remove(min(top))

        
        return min(top) if len(top) == 3 else max(top)