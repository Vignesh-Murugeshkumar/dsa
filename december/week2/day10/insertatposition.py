class Node:
    def __init__(self,data):   
        self.data =data
        self.next =None
        self.prev =None

def insertatposition(head,pos,data):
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
def display(head):
    temp=head
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next

if __name__=="__main__":
    head=None
    head=insertatposition(head,1,10)
    head=insertatposition(head,2,20)
    head=insertatposition(head,3,30)
    head=insertatposition(head,4,40)
    head=insertatposition(head,5,50)
    head=insertatposition(head,6,60)
    head=insertatposition(head,7,70)
    head=insertatposition(head,8,80)
    head=insertatposition(head,9,90)
    head=insertatposition(head,10,100)

    print("Before insertion")
    display(head)
    print()
    pos=3
    data=25
    head=insertatposition(head,pos,data)
    print("After insertion")
    display(head)   