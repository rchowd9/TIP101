Python Syntax

Floor Division
The // operator is also known as floor division. x // y returns the result of x divided by y rounded down to the nearest whole integer.

Example Usage:

print(5 // 2) # Prints 2 because 5 / 2 = 2.5 which rounded down is 2

print(10 // 2) # Prints 5 because 10 // 2 = 5 which is already an integer

Recursion
Put simply, recursion is the process of a function calling itself.

Example Usage:


def recursive_crash():
    print("I will run forever")
    recursive_crash() 

If we call the function recursive_crash() above, it will print "I will run forever" and then call itself, causing the function to execute again. "I will run forever" will repeat again, and the function will call itself again. This will happen over and over until your program crashes.


Iteration vs Recursion
Like a for loop or while loop (also referred to as iteration), recursion is a way to repeatedly execute a chunk of code. In fact, recursion and iteration both achieve the same goal (repetition), but with inverse approaches.

Iteration uses a bottom-up approach. It begins by solving the smallest subproblem and then works it way up to solving larger and larger subproblems, working our way up to a solution to the overall problem.

In contrast, recursion uses a top-down approach. It takes the overall problem and breaks it apart into smaller and smaller subproblems until it finally finds one that can be solved readily. Then, if necessary, recursion follows the same pattern as iteration of using the subproblem solutions to build back up to the overall solution.

Example Usage:

Iterative Approach	Recursive Approach
def count_iterative(num):
    i = 1
    while i <= num:
        print(f"Count {i}!")
        i += 1
        
def count_recursive(num):
    print(f"Count {num}!")
    if num == 1:
        return
    else:
       count_recursive(num - 1)
        
Input: 5
Output:
"Count 1!"
"Count 2!"
"Count 3!"
"Count 4!"
"Count 5!"
Input: 5
Output:
"Count 5!"
"Count 4!"
"Count 3!"
"Count 2!"
"Count 1!"
In the example above, the iterative approach uses a loop to repeat code. A loop variable i is initialized, and Count {i} is printed once, and then the function works forward, repeating the loop body. We move towards ending the repetition by incrementing i to a larger or larger value until the overall goal is achieved (printing Count {i} i number of times).

In contrast, the recursive function starts by printing the input value, num, then creates repetition by calling itself so that the function body repeats. It moves towards terminating the repetition by decrementing the argument num with each new function call, finally terminating the cycle of function calls with a return statement when we reach the smallest possible value for num, 1.


Building a Recursive Function
Every recursive function has at least two main components:

The base case End condition. Describes the condition and code that should run when we want our function to stop making recursive calls. Often the base case is the smallest subproblem of the overall problem we are working to solve.
The recursive case Code to execute in all other cases. The recursive case calls the function again, but usually passes in a smaller or simpler input to move us closer to reaching the base case.
def count_recursive(num):
    # Action to repeat
    print(f"Count {num}!")

    # Base Case: If num is 1 we want to stop counting down
    if num == 1:
        # Terminate the function by returning
        return

    # Recursive Case: If num is larger than 1
    else:
       # Call count_recursive() again, but decrement the input value by 1
       count_recursive(num - 1)
A recursive function may have multiple base cases. This is useful when we have multiple conditions under which we want to stop repeating our function body and want to specify different behavior for each condition.

Example Usage:

# Check if a given value is odd
def is_odd(n):

  # Base Case 1: n is 0, which is not odd  
  if n == 0:
    # Return False
    return False
  # Base Case 2: n is 1, which is odd
  if n == 1:
    # Return True
    return True

  # Recursive case: n is greater than 1
  else:
    # Check if the input subtracted by 2 is odd
    # If n - 2 is odd, n must also be odd
    return is_odd(n - 2)

test_odd_value = is_odd(5) 
test_even_value = is_odd(6)

print(test_odd_value) # Prints True
print(test_even_value) # Prints False
A recursive function may also have multiple recursive cases. This is useful when we want to specify different behavior depending on some condition(s).

Example Usage:

# Count the number of even values in a list
def count_evens(lst):
  # Base case: The list is empty
  if not lst:
    # There are 0 even values in the list
    return 0
  
  # Recursive Case 1: The first value in the list is even
  if lst[0] % 2 == 0:
    # Count of even values is 1 + the count of evens in the rest of the list
    return 1 + count_evens(lst[1:])
  # Recursive Case 2: The first value in the list is odd
  else:
    # Count of even values is the count of evens in the rest of the list
    return count_evens(lst[1:])

output = count_evens([1, 2, 3, 4])
print(output) # Prints 2
When we create iterative algorithms, we often use an accumulator variable to collect our final result.

Example Usage:

def count_evens_iterative(lst):
    # Accumulator variable
    count = 0
    for num in lst:
        if num % 2 == 0:
            count += 1
    return count
In recursive functions, we instead use the return statement as our 'accumulator variable'. The return statements combines a specified return value for the current function call with the results of recursive calls to generate the final output value.

Example Usage:

  if lst[0] % 2 == 0:
    # Count of even values is 1 + the count of evens in the rest of the list
    return 1 + count_evens(lst[1:])
In the snippet of the recursive implementation of count_evens() above, the output value is 1 plus the return value of count_evens(lst[1:]).


Recursive Driver and Helper Functions
It is common to want to pass in extra data to our recursive calls. In this case, we can create a recursive helper function that takes in additional parameters so that we can pass along this extra data.

Example Usage:

def partition_evens_odds(lst):
  return recurse_partition(lst, [], [])

def recurse_partition(lst, evens, odds):
  if not lst:
      return evens, odds
  if lst[0] % 2 == 0:
      evens.append(lst[0])
  else:
      odds.append(lst[0])
  return recurse_partition(lst[1:], evens, odds)


lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
evens, odds = partition_evens_odds(lst)
print(evens) # Prints: [2, 4, 6, 8]
print(odds)  # Prints: [1, 3, 5, 7, 9]
partition_evens_odds() takes in a given list and returns two new lists: one with all the odd values in the input list, and one with all the even values in the input list. It only accepts one parameter: the input list.

To solve the problem recursively, we need to pass in our result lists evens and odds to each recursive call so that we can append new values to the lists. But those lists don't exist yet! So we create a helper function that takes in two additional parameters, evens and odds. Then the main 'driver' function creates initial values (empty lists) to pass in as arguments and calls the helper function which executes the recursive logic.

If we were to initialize the empty lists and put any recursive function calls inside the main function, any additions to the list, would be overwritten by the recursive call.


def partition_evens_odds(lst):
    evens = [] # evens becomes an empty list every time we call the function
    odds = [] # odds becomes an empty list every time we call the function
    if not lst:
        return evens, odds
    if lst[0] % 2 == 0:
        evens.append(lst[0])
    else:
        odds.append(lst[0])
    return partition_evens_odds(lst[1:])
When we use recursive helper functions, the driver function usually does very little. It may handle a base case, but its primary job is to make the first call to the recursive helper function, passing in initial values for any parameters the helper function needs that were not passed to the driver function. The helper function then does all the work!

We could solve this problem without the helper function:

def partition_evens_odds(lst, evens, odds):
  if not lst:
      return evens, odds
  if lst[0] % 2 == 0:
      evens.append(lst[0])
  else:
      odds.append(lst[0])
  return partition_evens_odds(lst[1:], evens, odds)


lst = [1, 2, 3, 4, 5, 6, 7, 8, 9]
evens, odds = partition_evens_odds(lst, [], []) # User has to pass in empty lists to hold result
print(evens) # Prints: [2, 4, 6, 8]
print(odds)  # Prints: [1, 3, 5, 7, 9]
However, in this case the user needs to pass in an initial list for the evens and odds parameter, which doesn't provide a good user experience.


Divide & Conquer Algorithms
Divide and Conquer is an algorithmic technique that solves problems by breaking the overall problem down into subproblems of the same type, solving each subproblem, and then combining the results to find the final answer.

The divide and conquer approach can be split into three basic steps:

Divide the overall problem into smaller subproblems.
Each subproblem should be solvable using the same technique.
The goal is to divide the problem into the smallest possible subproblems.
Conquer by solving each subproblem.
Solve each subproblem (often using recursion).
The smallest subproblems (base cases) can be solved directly without using recursion.
Combine the solutions to each subproblem to find the final result.
Combine the results of each subproblem to solve larger subproblems.
The goal is to find the final answer by merging the results of larger and larger subproblems.

Binary Search
Binary search is one of the most classic examples of a divide and conquer algorithm. Binary search finds the location of a given target value within a sorted list by dividing the list in half at each step. Regardless of the size of the list, we reduce the area we need to search by half by using logic to determine which half of the list contains the target value at each step. This creates an incredibly efficient searching algorithm with just O(log n) time complexity!

Binary search can be split into the following steps:

Check whether the middle value of the list is the target value.
If the middle value is the target value, return the index of the middle/target value.
Otherwise determine whether the target value should be in the left or right half of the sorted list by checking whether the target value is smaller or larger than the middle value.
Perform a binary search on the half of the list that the target value must be in.
If at any point, we have a list that is empty or of size 1 and still have not found our target value, we can return None or -1 or some other value to indicate the target value is not in the list.
binary search step-by-step example looking for 5 in list of values 1...9


Merge Sort
Merge sort is another classic example of a divide and conquer algorithm. Merge sort is one of the most efficient sorting algorithms, sorting a given unsorted list in O(n log n) time.

Merge sort can be split into the following steps:

Divide the list into two halves at each step until we have sublists of length 1.
Conquer each subproblem, by sorting each sublist (A sublist of length 1 is already sorted).
Combine the sorted sublists by merging them together. Compare matching indices of two sublists to place them in sorted order.
Merge sort example showing index calculations used to split and merge the lists

