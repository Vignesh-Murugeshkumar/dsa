class Node:
    def __init__(self, data):   # data -> value stored in node
        self.data = data
        self.next = None
        self.prev = None
def inseratend(head,data):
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
def deletenodefromend(head,n):
    temp=head
    count=0
    while temp is not None:
        count+=1
        temp=temp.next
    temp=head
    while temp is not None:
        if count==n:
            if temp.prev is not None:
                temp.prev.next=temp.next
            else:
                head=temp.next
            if temp.next is not None:
                temp.next.prev=temp.prev
            break
        else:
            temp=temp.next
        count-=1
    return head
def display(head):
    temp=head
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next
if __name__=="__main__":
    head=None
    head=inseratend(head,10)
    head=inseratend(head,20)
    head=inseratend(head,30)
    head=inseratend(head,40)
    head=inseratend(head,50)
    head=inseratend(head,60)
    head=inseratend(head,70)
    head=inseratend(head,80)
    head=inseratend(head,90)
    head=inseratend(head,100)

    print("Before deletion")
    display(head)
    print()
    n=3
    head=deletenodefromend(head,n)
    print("After deletion")
    display(head)