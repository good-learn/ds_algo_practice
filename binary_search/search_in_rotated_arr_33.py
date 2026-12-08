"""There is an integer array nums sorted in ascending order (with distinct values).

Prior to being passed to your function, nums is possibly left rotated at an unknown index k (1 <= k < nums.length) 
such that the resulting array is [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]] (0-indexed). 
For example, [0,1,2,4,5,6,7] might be left rotated by 3 indices and become [4,5,6,7,0,1,2].

Given the array nums after the possible rotation and an integer target, 
return the index of target if it is in nums, or -1 if it is not in nums.

You must write an algorithm with O(log n) runtime complexity.
Example 1:

Input: nums = [4,5,6,7,0,1,2], target = 0
Output: 4"""


## TC: O(log n)
## SC : O(1)

def search(nums, target):
    left, right = 0, len(nums)-1

    while left <=right:
        
        mid = left + (right - left)//2
        
        #check if mid is target
        if nums[mid] == target:
            return mid

        #check if left is sorted array
        if nums[mid] >= nums[left]:
            #check if target lies in the sorted array
            if (target >= nums[left]) and (target < nums[mid]):
                right = mid - 1
            else:
                left = mid + 1
        else: # if right is sorted array
            # check if target lies in the array
            if (target > nums[mid]) and (target <= nums[right]):
                left = mid + 1
            else:
                    right = mid -1

    return -1

nums = [4,5,6,7,0,1,2]
target = 0
print(search(nums, target))