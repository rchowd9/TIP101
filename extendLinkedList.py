 def extend_linked_list(tail, values):
26    # Write your code here
27    current = tail
28    for value in values:
29        new_node = Node(value)
30        current.next = new_node
31        current = new_node
