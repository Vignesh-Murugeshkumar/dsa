class Node:
    def __init__(self, data):   # data -> value stored in node
        self.data = data
        self.next = None
        self.prev = None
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

    temp=head
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next