Python Syntax
Inner/Nested Functions
An Inner Function, also called a nested function, is a function defined inside of another function.

Example Usage:

# Outer function
def print_sum(x, y):
    
    # Inner function
    def get_sum():
        return x + y

    total = get_sum()
    print(f"{x} + {y} is {total}")

print_sum(1, 2) # Prints: 1 + 2 is 3
The inner function has access to any variables and parameters defined by the outer function. In the example above, the inner function get_sum() has access to print_sum()'s parameters even though they are not passed in to get_sum().

Inner functions are only available within the scope of the outer function. They are commonly used to define helper functions that will only be called by the main function, and won't be used anywhere else in the program.

Example Usage:

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorder_traversal(root):
    def inorder(node, result):
        if node:
            inorder(node.left, result)  # Traverse the left subtree
            result.append(node.val)     # Visit the root
            inorder(node.right, result) # Traverse the right subtree
    
    result = []
    inorder(root, result)
    return result
The function inorder_traversal() above returns the inorder traversal of a node's values as a list. The logic of the helper function inorder() is specific to conducting an inorder traversal and is unlikely to be used anywhere else in the program. Encapsulating inorder() within inorder_traversal() as an inner function can help keep code organized and modular.


Ternary Operators
A ternary operator is special shorthand syntax that allows us to write simple if-else conditions on a single line.

The general syntax for a single line if-else statement is:

value_if_true if condition else value_if_false
Example Usage:

a = 10
b = 20

# ternary operator
max_value = a if a > b else b

# normal conditional syntax
if a > b:
    max_value = a
else: 
    max_value = b

List Comprehensions
A List Comprehension is special shorthand syntax that provides a concise way to create a new list based on values from another list.

The general syntax for a list comprehension is:

[new_list_value for item in existing_list]
Example Usage:

numbers = [1, 2, 3, 4, 5]

# List comprehension syntax
squared_numbers = [num**2 for num in numbers]

print(squared_numbers) # Prints: [1, 4, 9, 16, 25]

# For loop syntax
squared_numbers = []
for num in numbers:
    squared_numbers.append(num ** 2)

print(squared_numbers) # Prints: [1, 4, 9, 16, 25]
The syntax can be expanded to filter elements from the original list using a conditional statement. The general expanded syntax is:

[new_list_value for item in existing_list if condition]
Example Usage:

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Only square numbers less than 5
squared_numbers = [num**2 for num in numbers if num < 5 ]

print(squared_numbers) # Prints: [1, 4, 9, 16]

# For loop syntax
squared_numbers = []
for num in numbers:
    if num < 5:
        squared_numbers.append(num ** 2)

print(squared_numbers) # Prints: [1, 4, 9, 16]

We can also use the same concept to perform a dictionary comprehension. The general syntax for a dictionary comprehension is:

{key_expression: value_expression for item in iterable if condition}
Example Usage:

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Dictionary comprehension syntax
squared_dict = { num : num **2 for num in numbers if num < 5}

print(squared_dict) # Prints {1: 1, 2: 4, 3: 9, 4: 16}

# For loop syntax
squared_dict = {}
for num in numbers:
    if num < 5:
        squared_dict[num] = num ** 2
print(squared_dict) # Prints {1: 1, 2: 4, 3: 9, 4: 16}
In the above example, a dictionary comprehension is used to map each number in the list of integers numbers to its square as long as the number is less than 5.
