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

def insertatposition(head,pos,data):
    if pos<1:
        return head
    newNode=Node(data)
    if pos==1:
        newNode.next=head
        if head is not None:
            head.prev=newNode
        head=newNode
        return head
    temp=head
    count=1
    while temp is not None and count<pos-1:
        temp=temp.next
        count+=1
    if temp is None:
        return head
    newNode.next=temp.next
    newNode.prev=temp
    if temp.next is not None:
        temp.next.prev=newNode
    temp.next=newNode
    return head

def deleteatposition(head,pos):
    if head is None or pos<1:
        return head,None
    temp=head
    if pos==1:
        head=head.next
        if head is not None:
            head.prev=None
        temp.next=None
        return head,temp
    count=1
    while temp is not None and count<pos:
        temp=temp.next
        count+=1
    if temp is None:
        return head,None
    if temp.prev is not None:
        temp.prev.next=temp.next
    if temp.next is not None:
        temp.next.prev=temp.prev
    temp.prev=None
    temp.next=None
    return head,temp

def deleteandreturnonlypointer(head,n):
    if head is None:
        return head,None
    temp=head
    while temp is not None:
        if temp.data==n:
            if temp.prev is not None:
                temp.prev.next=temp.next
            else:
                head=temp.next
            if temp.next is not None:
                temp.next.prev=temp.prev
            temp.prev=None
            temp.next=None
            return head,temp
        temp=temp.next
    return head,None

def display(head):
    temp=head
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next
    print()

if __name__=="__main__":
    head=None
    head=insertatend(head,10)
    head=insertatend(head,20)
    head=insertatend(head,30)
    head=insertatend(head,40)
    head=insertatend(head,50)
    head=insertatend(head,60)
    head=insertatend(head,70)
    head=insertatend(head,80)
    head=insertatend(head,90)
    head=insertatend(head,100)

    print("Before deletion")
    display(head)
    n=30
    head,deleted=deleteandreturnonlypointer(head,n)
    print("After deletion")
    display(head)
    if deleted is not None:
        print("Deleted node data:",deleted.data)