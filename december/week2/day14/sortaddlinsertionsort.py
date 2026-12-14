class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None
def insertionatend(head,data):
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
def insertionSort(head):
    if head is None or head.next is None:
        return head
    sortedhead=head
    curr=head.next
    sortedhead.next=None
    while curr is not None:
        nextNode=curr.next
        if curr.data<sortedhead.data:
            curr.next=sortedhead
            sortedhead.prev=curr
            sortedhead=curr
        else:
            temp=sortedhead
            while temp.next is not None and temp.next.data<curr.data:
                temp=temp.next
            curr.next=temp.next
            if temp.next is not None:
                temp.next.prev=curr
            temp.next=curr
            curr.prev=temp
        curr=nextNode
    return sortedhead
if __name__=="__main__":
    head=None
    head=insertionatend(head,5)
    head=insertionatend(head,3) 
    head=insertionatend(head,8)
    head=insertionatend(head,1)
    head=insertionatend(head,7)
    head=insertionSort(head)
    temp=head
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next
    print()