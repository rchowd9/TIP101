 def copy_first_n_nodes(head, n):
   if head is None or n <= 0:
     return None
   new_head = Node(head.value)
   current_new = new_head
   current_old = head.next  
   count = 1
   while current_old is not None and count < n:
     current_new.next = Node(current_old.value)
     current_new = current_new.next
     current_old = current_old.next
     count += 1
  return new_head
