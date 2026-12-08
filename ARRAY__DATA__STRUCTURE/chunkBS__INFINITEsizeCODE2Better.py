def first_inf_index_in_infinite_arr(arr, target):
    # base conditions
    if not arr:
        return -1
    if arr[0] == target:
        return 0

    # Step 1: March forward by doubling 'high' until we land on or pass an infinity
    high = 1

    # Keep doubling until arr[high] becomes infinity
    while arr[high] != target:
        high = high * 2  # No complex calculations or temp variables needed!

    # Step 2: Extract our binary search box boundaries
    # The right wall is where we stopped (high).
    # The left wall is the last step that failed to find infinity (high // 2).
    start = high // 2
    end = high

    # Step 3: Run your custom pointer crossover binary search
    while start <= end:
        mid = start + (end - start) // 2

        if arr[mid] != target:  # Standardized to use your input 'target'
            start = mid + 1
        else:
            end = mid - 1

    return start


if __name__ == "__main__":
    # Your custom mixed numbers test array
    arr = [-27, 8, 9, 2, 7, 5, -89, 85, 2, 9, 2, 7, 0, 6, 7] + [float('inf')] * 1000000

    # target = 15 (The first infinity sits exactly at index 15)
    first_inf_index = first_inf_index_in_infinite_arr(arr, target=float('inf'))

    print(f"found 1st inf index {first_inf_index}")  # Output: found 1st inf index 15
