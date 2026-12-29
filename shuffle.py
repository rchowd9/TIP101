 def shuffle(head):
23    # Write your code here
24    if not head or not head.next:
25        return 
26        
27    current = head
28    
29    while current and current.next:
30        current.value, current.next.value = current.next.value, current.value
31        
32        current = current.next.next
