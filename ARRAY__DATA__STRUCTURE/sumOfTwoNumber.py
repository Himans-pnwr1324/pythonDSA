def twoSum(arr,target): #   two pointer
    start = 0
    end = len(arr) - 1

    while(start < end):

        # arr = 20 40 60 80 90 120 210   , target = 210
        sum = arr[start] + arr[end]
        if sum == target:
            return arr[start], arr[end]
       # below two for movement of start and end
        if sum > target: # means sum of start and end < target (210) then means forward we need bigger sum
            end = end - 1 # ek kam so that can again sum same starting value and end - 1 value so that achieve = target
        if sum < target:
            start = start + 1 # ek more so that same end + start + 1 == target

    return None # nothing pair found the sum

if __name__ == "__main__":
    arr = [20,40,60,80,90,120,210]

    found_indices = twoSum(arr, target=210)

    print('Te sum of two index ',found_indices)

