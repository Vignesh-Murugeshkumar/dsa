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
def getMiddle(head):
    if head is None:
        return head
    slow=head
    fast=head
    while fast.next is not None and fast.next.next is not None:
        slow=slow.next
        fast=fast.next.next
    return slow
def sortedMerge(left,right):
    if left is None:
        return right
    if right is None:
        return left
    if left.data<=right.data:
        result=left
        result.next=sortedMerge(left.next,right)
        if result.next is not None:
            result.next.prev=result
        result.prev=None
    else:
        result=right
        result.next=sortedMerge(left,right.next)
        if result.next is not None:
            result.next.prev=result
        result.prev=None
    return result
def mergeSort(head):
    if head is None or head.next is None:
        return head
    mid=getMiddle(head)
    nextToMid=mid.next
    mid.next=None
    left=mergeSort(head)
    right=mergeSort(nextToMid)
    sortedList=sortedMerge(left,right)
    return sortedList   
if __name__=="__main__":
    head=None
    head=insertionatend(head,5)
    head=insertionatend(head,3) 
    head=insertionatend(head,8)
    head=insertionatend(head,1)
    head=insertionatend(head,7)
    head=mergeSort(head)
    temp=head
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next
    print()