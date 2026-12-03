class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode(val={self.val})"


def nthelementfromend(head, n):
    if head is None or n <= 0:
        return None
    fast = head
    slow = head
    for _ in range(n):
        if fast is None:
            return None
        fast = fast.next
    while fast:
        slow = slow.next
        fast = fast.next
    return slow


def build_linked_list(arr):
    if not arr:
        return None
    head = ListNode(arr[0])
    current = head
    for val in arr[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


arr = [1, 2, 3, 4,7,9,8, 5]
head = build_linked_list(arr)
n = 2
node = nthelementfromend(head, n)
print(node.val if node else None)  