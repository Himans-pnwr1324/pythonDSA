def binarySearch(arr):
    start = 0
    end = len(arr) -1
    ans = -1 #not found initially

    while(start <= end):
        mid = start + (end - start) // 2
        if arr[mid] == float('inf'):
            ans = mid
            end = mid - 1
        else:
            start = mid + 1

    return ans

if __name__ =="__main__":
    arr = [-27, 8, 9, 2, 7, 5, -89, float('inf'), float('inf'), float('inf'), float('inf'), float('inf'), ]

    try:
        found_inf = binarySearch(arr)

        if found_inf != -1:
            print(f"First inf found at index {found_inf}")
        else:
            print('not found or none inf in the array presents!!')

    except ValueError:
        print("nothing in the array")