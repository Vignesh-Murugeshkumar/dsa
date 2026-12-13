class Node:
    def __init__(self, data):   
        self.head=data
        self.next=None
        self.prev=None
        self.random=None
def insertatend(head, data):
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
def clone(head):
    if head is None:
        return None
    curr=head
    while curr is not None:
        copy=Node(curr.head)
        nxt=curr.next
        curr.next=copy
        copy.prev=curr
        copy.next=nxt
        if nxt is not None:
            nxt.prev=copy
        curr=nxt
    curr=head
    while curr is not None:
        copy=curr.next
        if curr.random is not None:
            copy.random=curr.random.next
        curr=copy.next
    curr=head
    copyHead=head.next
    while curr is not None:
        copy=curr.next
        nxt=copy.next
        curr.next=nxt
        if nxt is not None:
            nxt.prev=curr
        if nxt is not None:
            copy.next=nxt.next
            if nxt.next is not None:
                nxt.next.prev=copy
        else:
            copy.next=None
        curr=nxt
    return copyHead
if __name__=="__main__":
    head=None
    head=insertatend(head,10)
    head=insertatend(head,20)
    head=insertatend(head,30)
    head=insertatend(head,40)
    head=insertatend(head,50)
    head.random=head.next.next
    head.next.random=head
    head.next.next.random=head.next.next.next
    head.next.next.next.random=head.next
    head.next.next.next.next.random=head    
    clonedHead=clone(head)
    temp=clonedHead 
    while temp is not None:
        print("Node:",temp.head,end=" ")
        if temp.random is not None:
            print("Random:",temp.random.head)
        else:
            print("Random: None")
        temp=temp.next
