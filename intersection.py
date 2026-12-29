 def find_intersection(head_a, head_b):
   dict = {}
   while head_a:
   dict[head_a] = 1
   head_a = head_a.next
   while head_b:       
   if head_b in dict:
     return head_b
     head_b = head_b.next
  return None
