def singleMerge(arr):
    l = 0
    h = len(arr) - 1  # Fix 1: Last valid index (7)
    mid = (l + h) // 2  # mid becomes 3 (index of 12)

    i = l  # Starts at 0 (points to 2)
    j = mid + 1  # Starts at 4 (points to 3)
    c = []

    while i <= mid and j <= h:
         if arr[i] < arr[j]:
             c.append(arr[i])
             i +=1
         else:
             c.append(arr[j])
             j +=1
         # remaining element of a[] array and b[] array
    while i<= mid:
             c.append(arr[i])
             i +=1
    while j<=h:
             c.append(arr[j])
             j +=1

    return c

if __name__ == "__main__":
    arr = [2,5,8,12,3,6,7,10]

    merge = singleMerge(arr)
    print("merged :", merge)
