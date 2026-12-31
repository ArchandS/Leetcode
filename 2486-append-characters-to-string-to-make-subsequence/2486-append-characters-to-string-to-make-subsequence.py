class Solution(object):
    def appendCharacters(self, s, t):
        left=0
        right=0
        while left<len(s) and right<len(t):
            if s[left]==t[right]:
                right+=1
            left+=1
        return len(t)-right




        