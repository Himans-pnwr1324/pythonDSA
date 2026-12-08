def findMax(arr,low,high):
    if low == high:
        return arr[low]

    max = 0
    mid = low + (high - low) // 2

    leftmax = findMax(arr,low,mid)
    rightmax = findMax(arr,mid + 1, high)

    if leftmax > rightmax:
        max = leftmax
    else:
        max = rightmax

    return max

def findMin(arr,low,high):
    if arr[low] == arr[high]:
        return arr[low]

    min = 0
    mid = low + (high - low) // 2

    leftmin = findMin(arr, low, mid)
    rightmin = findMin(arr, mid + 1, high)

    if leftmin < rightmin:
        min = leftmin
    else:
        min = rightmin

    return min

if __name__ == "__main__":
    arr = [20,40,60,100,90,80,35,10]
    l , h = 0 , len(arr) - 1

    mx = findMax(arr,l,h)
    mn = findMin(arr,l,h)

    print(f'Maximum: {mx} and Minimum: {mn}')
