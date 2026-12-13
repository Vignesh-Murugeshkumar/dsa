class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        def getNext(n):
            total=0
            while n>0:
                digit=n%10
                total+=digit*digit
                n=n//10
            return total


        fast=slow=n
        while True:
            slow=getNext(slow)
            fast=getNext(getNext(fast))
            if fast == 1:
                return True

            if slow == fast:
                return False 
    