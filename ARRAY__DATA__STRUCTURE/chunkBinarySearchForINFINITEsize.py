#Given an infinite or unbounded array where regular numbers transition into trailing infinities,
#find the exact boundary index of the first float('inf').Because the array size is unknown,
# the solution must dynamically discover its own boundaries and run in optimal O(log2.target) time.

def first_inf_index_in_infinite_arr(arr, target):
    # base conditions
    if not arr:
        return -1
    if arr[0] == target:
        return 0

    #step 1 --->>>> make a chunk or piece of array with start and end to apply binary search in it
    start = 0
    end = 1  # a size = 2 Chunk to search the target inf in it

    ## we need the target in the chunk and if the TARGET IS >>> THEN THE END OR THE SIZE OF ARRAY CHUNK THEN
    while target != arr[end]:
        new_start = end + 1 # or can use temp = end + 1
        end = end + (end - start + 1) * 2 # old_end + (old_end - old_start + 1) * 2 to double the size dynamically
        start = new_start # or start = temp

    ## THE ABOVE PROVIDE A CHUNK OR PIECE OF ARRAY WITH START AND END RANGE TO FIND THE 'INF'

    while start <= end:
        mid = start + (end - start) // 2

        if arr[mid] != float('inf'):
            start = mid + 1
        else:
            end = mid - 1
    return start

if __name__ =="__main__":
    arr = [-27, 8, 9, 2, 7, 5, -89, 85,2,9,2,7,0,6,7] + [float('inf')] * 10000000

    first_inf_index = first_inf_index_in_infinite_arr(arr, target=float('inf'))

    print(f"found 1st inf index {first_inf_index}")