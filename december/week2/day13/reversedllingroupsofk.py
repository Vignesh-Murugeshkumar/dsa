class Node:
    def __init__(self,data):
        self.head=data
        self.next=None
        self.prev=None

def insertatend(head,data):
    newNode=Node(data)
    if head is None:
        head=newNode
        return head
    temp=head
    while temp.next is not None:
        temp=temp.next
    temp.next=newNode
    newNode.prev=temp
    return head

def reverseinkgroups(head,k):
    if head is None or k<=1:
        return head
    curr=head
    newHead=None
    prevGroupTail=None
    while curr is not None:
        groupStart=curr
        temp=curr
        count=0
        while temp is not None and count<k:
            temp=temp.next
            count+=1
        nextGroupHead=temp
        prevNode=None
        while curr is not None and count>0:
            nxt=curr.next
            curr.next=prevNode
            curr.prev=nxt
            prevNode=curr
            curr=nxt
            count-=1

        if newHead is None:
            newHead=prevNode
            newHead.prev=None
        else:
            prevGroupTail.next=prevNode
            prevNode.prev=prevGroupTail
        prevGroupTail=groupStart
        curr=nextGroupHead
    if prevGroupTail is not None:
        prevGroupTail.next=None
    return newHead

if __name__=="__main__":
    head=None
    head=insertatend(head,10)
    head=insertatend(head,20)
    head=insertatend(head,30)
    head=insertatend(head,40)
    head=insertatend(head,50)
    k=2
    head=reverseinkgroups(head,k)
    temp=head
    while temp is not None:
        print(temp.head,end=" ")
        temp=temp.next
    print()