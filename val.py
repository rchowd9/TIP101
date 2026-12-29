 def find_val(names, val):
22    # Write your code here
23        
24    left = 0
25    right = len(names) - 1
26    result = -1
27    
28    while left <= right:
29        mid = (left + right) // 2
30        if names[mid] == val:
31            result = mid
32            right = mid - 1
33        elif names[mid] < val:
34            left = mid + 1
35        else:
36            right = mid - 1
37    return result
