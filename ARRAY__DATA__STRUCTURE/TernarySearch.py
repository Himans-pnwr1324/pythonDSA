from scipy.ndimage import fourier_shift


def ternarySearch(arr,target):
    start = 0
    end = len(arr) - 1

    while start <= end:
        mid1 = start + (end - start) // 3 # why Int. division by 3 because this is ternary search which also means 3 parts
        mid2 = end - (end - start) // 3

        if arr[mid1] == target:
            return mid1
        elif arr[mid2] ==target:
            return mid2
        #  0   1  2   3  4  5    6   7  8

        # [20,25,47] [56,59,63] [65,79,82]  mid1 = 2 and mid2 = 6
        #  part1      part2      part3     #let target = 79
        #mid1 = 2☝️     mid2 = 6☝️
        elif arr[mid2] < target:
            start = mid2 + 1
        elif arr[mid1] > target: #using recursive call here
            end = mid1 - 1
        else: # above search in two part of array part1 and part3 while part two is untouched form Range ==>>> mid1 + 1 to mid2 - 1
            start = mid1 + 1
            end = mid2 - 1
    return  -1 # not found

if __name__ =="__main__":
    arr = [20,25,47,56,59,63,65,79,82]
    target = 79

    found_target = ternarySearch(arr,target)

    if found_target != -1:
        print(f"Found at Index {found_target}")
    else:
        print(f"Not found means not present, so returning {found_target}")

# def ternarySearchRecursive(arr, start, end, target):
#     # Base Case: If the search space becomes invalid, the target is not present
#     if start > end:
#         return -1
#
#     # Divide the array into 3 parts
#     partition_size = (end - start) // 3
#     mid1 = start + partition_size
#     mid2 = end - partition_size
#
#     # Check if target is present at either checkpoint
#     if arr[mid1] == target:
#         return mid1
#     if arr[mid2] == target:
#         return mid2
#
#     # Decide which third to search next and make the recursive call
#     if target < arr[mid1]:
#         return ternarySearchRecursive(arr, start, mid1 - 1, target)  # Search 1st part
#     elif target > arr[mid2]:
#         return ternarySearchRecursive(arr, mid2 + 1, end, target)    # Search 3rd part
#     else:
#         return ternarySearchRecursive(arr, mid1 + 1, mid2 - 1, target) # Search 2nd (middle) part
#
# # Driver code to test the function
# if __name__ == "__main__":
#     arr = [20, 25, 47, 56, 59, 63, 65, 79, 82]
#     target = 79
#
#     # Initial call passes 0 as 'start' and the last index as 'end'
#     found_target = ternarySearchRecursive(arr, 0, len(arr) - 1, target)
#
#     if found_target != -1:
#         print(f"Found at Index {found_target}")
#     else:
#         print(f"Not found, returning {found_target}")
