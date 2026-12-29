 def sum_tree(root):
25    # Write your code here
26    if root is None:
27        return 0
28        
29    return (root.val + sum_tree(root.left) + sum_tree(root.right))
