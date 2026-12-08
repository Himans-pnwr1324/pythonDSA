# Application 1 of Array data structure = Searching an element in the array when you don't know the index, you have a value.
# Let's suppose the Value = 37
# Use of driver code syntax

def linearSearch(arr, target): # arr = l , target = n
    for i in range(len(arr)):
        if arr[i] == target:
            return i     #  <--- If the first item doesn't match, we land here and if -->> else is just in same block and suppose
# 1. Do NOT put 'else' inside the 'if'; if i=10 and target=35, it returns -1 immediately and exits early.
# 2. Instead, use Python's 'for-else' structure by aligning the 'else' block with the 'for' loop.
# 3. This ensures the loop checks every element first, returning -1 only if the entire array has no match.

    else:    # Runs ONLY after the whole loop finishes and finds nothing

        return -1

if __name__ == "__main__":
    arr = [10,15,35,14,25,36,18,37,19,38,28]

    try:
        n = int(input('Enter N = '))

        result = linearSearch(arr, n)

        if result != -1:  # means result = got it value
            print(f'Element found at {result + 1}th position') # this code return the index, if you need the position nothing result + 1
        else:
            print('Element not in Array')
    except ValueError:
        print("Type Valid Element Again!!")