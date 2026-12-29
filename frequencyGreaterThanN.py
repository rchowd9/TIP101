19 def frequency_greater_than_n(nums, n):
20    # Write your code here
21    count_dict = {}
22    for num in nums:
23        count_dict[num] = count_dict.get(num,0) + 1
24        
25    output = {}
26    for num, count in count_dict.items():
27        if count > n:
28            output[num] = count
Riasat Chowdhury
Candidate Report Page 10 of 12
29    return output
