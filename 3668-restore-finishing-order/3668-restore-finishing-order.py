class Solution(object):
    def recoverOrder(self, order, friends):
        a=set(friends)
        output=[]
        for i in order:
            if i in a:
                output.append(i)
        return output