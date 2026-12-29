def findMin(lst):
  min = lst[0]
  for i in lst[1:]:
    if i < min:
      min = i
