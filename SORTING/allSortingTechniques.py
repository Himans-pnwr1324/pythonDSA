class SortingApp:
    def bubbleSort(self, arr):
        n = len(arr)
        # Outer loop runs n times
        for i in range(n):
            # Inner loop shrinks each pass since elements at the end are already sorted
            for j in range(0, n - 1 - i):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr

    def selectionSort(self, arr):
        n = len(arr)

        for i in range(n): # i = j = k = 0 all start form zero '0'
            k = i  # 1. Assume the current position 'i' has the smallest value

# 2. Start 'j' at 'i + 1' to skip comparing 'i' with itself. Only scan the remaining UN-SORTED numbers to the right.
            for j in range(i + 1, n):
                if arr[j] < arr[k]: # if in array after some iter. j moves to place where j < k move or put k at where j is now
                     k = j # Found a new smallest item at j and now j < k is true so place k at j so that j keep check in array and so same again and again..

# think like i and k at still top and j is moving and i never moves and j only moves and keep checking is j < k when true
# k = j, k came where j is now and j still moving and when found another j which is < to k, again k comes to that place until n.
# and last j end and k standing second smallest and then interchange or swap k and i,

# 3. Swap the smallest item k (by j) found into its correct spot at 'i' ===>>>> interchange them
            arr[i], arr[k] = arr[k], arr[i]
        return arr

    def insertionSort(self, arr):
        n = len(arr)

        for i in range(1,n): # we assume first element at 0th index is already sorted
            x = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > x:
                arr[j + 1] = arr[j]
                j = j - 1

            arr[j + 1] = x

        return arr

    def partitionSort(self, arr, l, h):
        pivot = arr[l]
        i = l + 1
        j = h

        # i = 1 and j = 6
        while i <= j: # arr = [70, 20, 50, 30, 90, 5, 15]
            while i <= h and arr[i] <= pivot:
                i += 1
            while j >= l and arr[j] > pivot:
                j -= 1
            if i < j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1

        arr[l], arr[j] = arr[j], arr[l]
        return j

    def quickSort(self, arr, l=0, h=None):
        if h is None:
            h = len(arr) - 1  # Dynamically computes upper index boundary on loop initialization

        if l < h:
            j = self.partitionSort(arr, l, h)
            self.quickSort(arr, l, j - 1)
            self.quickSort(arr, j + 1, h)
        return arr  # Returns the sorted array back to your menu print statement

    def mergeSort(self, arr, l=0, h=None):  # Added default bounds to protect the menu call
        if h is None:
            h = len(arr) - 1

        if l < h:
            mid = l + (h - l) // 2
            self.mergeSort(arr, l, mid)  # Fixed: Added self.
            self.mergeSort(arr, mid + 1, h)  # Fixed: Added self.

            # Merge step logic
            c = []  # Initialize fresh temporary list
            i = l
            j = mid + 1  # Fixed: Removed the trailing comma tuple trap

            while i <= mid and j <= h:
                if arr[i] < arr[j]:
                    c.append(arr[i])
                    i += 1
                else:
                    c.append(arr[j])
                    j += 1

            while i <= mid:  # Fixed: Changed < to <=
                c.append(arr[i])  # Fixed: Changed a[i] to arr[i]
                i += 1

            while j <= h:
                c.append(arr[j])  # Fixed: Changed b[j] to arr[j]
                j += 1

            # Fixed: Safely copy the values from temporary list 'c' back into 'arr'
            for x in range(len(c)): # arr[l + x] = c[x] (Where l = 0)
                arr[l+ x] = c[x]

        return arr

if __name__ == "__main__":
    arr = [70, 20, 50, 30, 90, 5, 15]

    sorter = SortingApp()

    sorting_technique = {
        "1": sorter.bubbleSort,
        "2": sorter.selectionSort,
        "3": sorter.insertionSort,
        '4': sorter.quickSort,
        '5': sorter.mergeSort
    }

    while 1:
        print("\n1. Bubble Sort\n2. Selection Sort\n3. Insertion Sort\n4. Quick Sort\n5. Merge Sort\n6. Exit(press -1)")

        choice = input("Enter choice: ")
        if choice == '-1':
            print("Application Ended. Goodbye!")
            break

        if choice in sorting_technique:
            print(f"\nOriginal list: {arr}\nSorted list  : {sorting_technique[choice](arr.copy())}")
        else:
            print("Invalid choice!")
