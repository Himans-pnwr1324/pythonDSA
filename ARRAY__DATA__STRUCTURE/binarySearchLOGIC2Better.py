def binary_search(arr, target):

    start = 0
    end = len(arr) - 1

    while(start <= end):
        mid = start + (end - start) // 2
        if arr[mid] != float('inf'): ## purposely make the condition so that can search in the else part for rhs space if fails only then
            # wrna do it like  if fails or mid != inf then means in rhs the inf so
             start = mid + 1
        else:
            end = mid - 1
    return start ## because this loop will run one more step purposely and one place start will be > end and start pointing to next inf
# while end to normal variable

if __name__ == "__main__":
    arr = [-27, 8, 9, 2, 7, 5, -89, float('inf'), float('inf'), float('inf'), float('inf'), float('inf'), ]

    found_inf = binary_search(arr, target=float('inf'))

    print(f"found first inf in array at index {found_inf}")