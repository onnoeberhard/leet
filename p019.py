def sol(head, n):
    a = [None] * (n + 1)
    i = 0
    node = head
    while node:
        a[i] = node
        node = node.next
        i = (i + 1) % (n + 1)
    if a[i] is None: return head.next
    a[i].next = a[i].next.next
    return head


def sol_old(head, n):
    # Compute length of list
    length = 0
    node = head
    while node:
        length += 1
        node = node.next
    
    if length == n:
        return head.next
    
    # Go to parent of node
    i = length - n
    node = head
    for j in range(i - 1):
        node = node.next
    
    # Remove node
    node.next = node.next.next
    
    return head
