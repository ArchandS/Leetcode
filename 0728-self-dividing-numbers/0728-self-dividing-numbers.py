class Solution(object):
    def selfDividingNumbers(self, left, right):
        a=[]
        for i in range(left,right+1):
            b=i
            while b:
                c=b%10
                if c==0 or i%c:
                    break
                b//=10
            else:
                a.append(i)
        return a

             

        