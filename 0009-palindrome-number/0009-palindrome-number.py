class Solution(object):
    def isPalindrome(self, s):
        if s<0 or(s%10==0 and s!=0):
            return False
        rev=0
        while rev<s:
            rev=rev*10+s%10
            s//=10
        return rev==s or s==rev//10


        
        
        