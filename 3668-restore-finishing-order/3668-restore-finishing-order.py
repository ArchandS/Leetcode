class Solution(object):
    def recoverOrder(self, order, friends):
        
        output=[]
        for i in order:
            if i in friends:
                output.append(i)
        return output