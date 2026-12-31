class Solution(object):
    def maxSum(self, nums1, nums2):
        left=0
        right=0
        sum1=0
        sum2=0
        mod=10**9+7
        ans=0
        while left<len(nums1) and right<len(nums2):
            if nums1[left]<nums2[right]:
                sum1+=nums1[left]
                left+=1
            elif nums1[left]>nums2[right]:
                sum2+=nums2[right]
                right+=1
            else:
                ans+=max(sum1,sum2)+nums1[left]
                sum1=0
                sum2=0
                left+=1
                right+=1
        while left<len(nums1):
            sum1+=nums1[left]
            left+=1
        while right<len(nums2):
            sum2+=nums2[right]
            right+=1
        ans+=max(sum1,sum2)
        return ans%mod


        