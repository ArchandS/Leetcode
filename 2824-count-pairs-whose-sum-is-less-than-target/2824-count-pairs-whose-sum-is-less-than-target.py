class Solution(object):
    def countPairs(self, nums, target):
        left=0
        right=len(nums)-1
        count=0
        nums.sort()
        while left<right:
            if nums[left]+nums[right]<target:
                count+=right-left
                left+=1
            else:
                right-=1
                
        return count

            
        