def binarySearchMatrix(arrMatrix, target):

    rows = len(arrMatrix) #####len(matrix) counts how many inner lists (rows) are inside the big outer list. for example 3 inner list = 3 rows
    cols = len(arrMatrix[0]) ######mtrix[0] targets the very first row [1, 2, 3, 4].
    ###################### len(matrix[0]) counts how many numbers are inside that single row so count...
    start = 0
    end = (rows * cols) - 1

    while start <= end:
        mid = start + (end - start) // 2

        # convert that mid in 2 - D Matrix
        row = mid // cols
        col = mid % cols

        arr = arrMatrix[row][col]

        if arr == target:
            return row,col
        elif arr < target:
            start = mid + 1
        else:
            end = mid - 1
    return -1, -1

if __name__ == "__main__":
    arr = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
    target = 8

    row,col = binarySearchMatrix(arr, target)

    if row != -1:
        print(f"found matrix target at row and columns: {[row]}{[col]} = 8 ")
    else:
        print('Element not present in the matrix')