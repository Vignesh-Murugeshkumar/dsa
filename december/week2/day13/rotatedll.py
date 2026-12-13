class Node:
    def __init__(self,data):
        self.data=data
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
def rotate(head,k):
    if head is None or k<=0:
        return head
    temp=head
    length=1
    while temp.next is not None:
        temp=temp.next
        length+=1
    k=k%length
    if k==0:
        return head
    temp=head
    count=1
    while count<length-k:
        temp=temp.next
        count+=1
    newHead=temp.next
    newHead.prev=None
    temp.next=None
    tail=newHead
    while tail.next is not None:
        tail=tail.next
    tail.next=head
    head.prev=tail
    return newHead

if __name__=="__main__":
    head=None
    head=insertatend(head,10)
    head=insertatend(head,20)
    head=insertatend(head,30)
    head=insertatend(head,40)
    head=insertatend(head,50)
    k=2
    head=rotate(head,k)
    temp=head
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next
    print()