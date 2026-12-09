class Solution(object):
    def findMin(self, nums):
        smallest = nums[0]
        for num in nums:
            if num < smallest:
                smallest = num
        return smallest
