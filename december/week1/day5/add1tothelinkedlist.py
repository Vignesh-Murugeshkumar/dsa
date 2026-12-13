''' structure of linked list Node
class Node:
    def __init__(self, data):   # data -> value stored in node
        self.data = data
        self.next = None
'''
class Solution:
    def addOne(self,head):
        # code here
        if head is None:
            return Node(1)
        prev=None
        curr=head
        while curr is not None:
            nextnode=curr.next
            curr.next=prev
            prev=curr
            curr=nextnode
        head=prev
        curr=head
        carry=1
        while curr is not None and carry !=0:
            total=curr.data+carry
            curr.data=total%10
            carry=total//10
            if carry==0 or curr.next is None:
                break
            curr=curr.next
        if carry !=0:
            curr.next=Node(carry)
        prev =None
        curr=head
        while curr is not None:
            nextnode=curr.next
            curr.next=prev
            prev=curr
            curr=nextnode
        return prev

#solved in geekforgeeks and pasted here
"""