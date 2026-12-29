 def contains_duplicate(nums):
19    count_dict = {}
20    for num in nums:
21        if num in count_dict:
22            return True
23        else:
24            count_dict[num] = 1
25    return False
