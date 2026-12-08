class Node:
    def __init__(self,data):   
        self.data =data
        self.next =None    
        self.prev =None

def insertAtHead(head,data):
    newNode=Node(data)
    if head is None:
        head=newNode
        return head
    newNode.next=head
    head.prev=newNode
    head=newNode
    return head


if __name__=="__main__":
    head=None
    head=insertAtHead(head,10)
    head=insertAtHead(head,20)
    head=insertAtHead(head,30)
    head=insertAtHead(head,40)
    head=insertAtHead(head,50)
    head=insertAtHead(head,60)
    head=insertAtHead(head,70)
    head=insertAtHead(head,80)
    head=insertAtHead(head,90)
    head=insertAtHead(head,100)

    temp=head
    while temp is not None:
        print(temp.data,end=" ")
        temp=temp.next