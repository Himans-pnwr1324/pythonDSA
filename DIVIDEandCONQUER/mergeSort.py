def mergeSort(arr,start,end):
    if start >= end:
        return start


    mid = start + (end - start) // 2

    mergeSort(arr,start,mid)
    mergeSort(arr,mid + 1, end)

    # merge()
    mergeSort(arr,start,mid,end)


if __name__ == "__main__":
    arr = [50,20,40,70,10,60,39,64]
    start = 0
    end = len(arr) - 1

    arr = mergeSort(arr,start,end)

    print(f"The Merge Sort: {arr}")