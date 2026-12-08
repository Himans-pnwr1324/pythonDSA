def heapify(arr, n, i):
    # Calculate indices of left and right children
    lchild = 2 * i + 1
    rchild = 2 * i + 2

    smallest = i

    # Check if left child exists by n (n show index exitst) and is smaller than current smallest
    if lchild < n and arr[lchild] < arr[smallest]:
        smallest = lchild

    # Check if right child exists and is smaller than current smallest
    if rchild < n and arr[rchild] < arr[smallest]:
        smallest = rchild

    # If the smallest is not the root, swap and continue heapifying down
    if smallest != i:
        arr[i], arr[smallest] = arr[smallest], arr[i]  # Swap
        heapify(arr, n, smallest)  # Recursive call


def build_MinHeap(arr, n):
    # Index of the last non-leaf node
    start_indx = n // 2 - 1

    # Perform heapify from the last non-leaf node up to the root
    for i in range(start_indx, -1, -1):
        heapify(arr, n, i)


if __name__ == "__main__":
    arr = [8, 3, 7, 12, 9, 10, 1, 22, 18, 16, 0]
    n = len(arr)
    build_MinHeap(arr, n)

    print(arr)