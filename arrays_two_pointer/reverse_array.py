"""Given an array of integers arr[], reverse the array in place.

Examples:

Input: arr[] = [1, 4, 3, 2, 6, 5] 
Output:  [5, 6, 2, 3, 4, 1]
Explanation: The elements are rearranged in reverse order, 
so the first element becomes the last, the second becomes the second last, and so on."""

## Brute force: using a new list data structure and iteration
# TC: O(n)
# SC: O(n)
def reverse_arr(arr):
    arr_rev = [] #return it if not in place required, else we copy the reversed to original return original array
    n = len(arr)
    
    # # using reverse range
    # for i in range(len(arr)-1, -1, -1):
    #     arr_rev.append(arr[i])
    
    # using pop
    while arr:
        arr_rev.append(arr.pop())
        
    for i in range(n):
        arr.append(arr_rev[i])
        
    return arr
arr = [1, 4, 3, 2, 6, 5]
print(reverse_arr(arr))

## Approach: Swapping using Two pointer
# TC: basically n/2 iteration, which approximates to O(n)
# SC: we are using l, r pointer that is just O(1)
def reverse_arr(arr):
    l, r = 0, len(arr)-1
    
    while l<=r:
        arr[l], arr[r] = arr[r], arr[l]
        l+=1
        r-=1
    
    return arr

arr = [1, 4, 3, 2, 6, 5, 8]
print(reverse_arr(arr))


## Approach: Swapping, traverse only half way, single pointer i
# TC: basically n/2 iteration, which approximates to O(n)
# SC: we are using l, r pointer that is just O(1)
def reverse_arr(arr):
    n = len(arr)
    
    for i in range(n//2):
        arr[i], arr[n-1-i] = arr[n-1-i], arr[i]

    return arr

arr = [1, 4, 3, 2, 6, 5, 8, 9, 11]
print(reverse_arr(arr))

## Approach: Builtin methods
# TC: O(n)
def reverse_arr(arr):
    return arr[::-1]

arr = [1, 4, 3, 2, 6, 5, 8, 9, 11]
print(reverse_arr(arr))