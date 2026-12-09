class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
def insertathead(head,data):
    newNode=Node(data)
    if head is None:
        head=newNode
        return head
    newNode.next=head
    head.prev=newNode
    head=newNode
    return head
def reverse(head):
    prev=None
    curr=head
    while curr is not None:
        curr.prev,curr.next=curr.next,prev
        prev=curr
        curr=curr.prev
    return prev
if __name__=="__main__":
    head=None
    head=insertathead(head,10)
    head=insertathead(head,20)
    head=insertathead(head,30)
    head=insertathead(head,40)
    head=insertathead(head,50)
    head=insertathead(head,60)
    head=insertathead(head,70)
    head=insertathead(head,80)
    head=insertathead(head,90)
    head=insertathead(head,100)

    result=reverse(head)
    temp=result
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next
    print()