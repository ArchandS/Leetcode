class Solution(object):
    def percentageLetter(self, s, letter):
        a=0
        for i in s:
            if i==letter:
                a+=1
        percentage=a*100/len(s)
        return percentage
        