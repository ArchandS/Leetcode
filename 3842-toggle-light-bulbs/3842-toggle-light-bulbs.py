class Solution(object):
    def toggleLightBulbs(self, bulbs):
        bulbs.sort()
        a=[]
        i=0
        while i<len(bulbs):
            if i+1<len(bulbs) and bulbs[i]==bulbs[i+1]:
                i+=2
            else:
                a.append(bulbs[i])
                i+=1
        return a



        