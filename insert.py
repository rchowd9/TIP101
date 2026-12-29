 def insert_node(root, val):
28    # Write your code here
29    if root is None:
30        return TreeNode(val)
31    if val < root.val:
32        root.left = insert_node(root.left, val)
33        
34    else:
35        root.right = insert_node(root.right, val)
36        
37    return root
