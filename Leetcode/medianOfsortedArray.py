class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums = sorted(nums1 + nums2)
        n = len(nums)
        if n % 2 == 0: # if single array/list of number is even
            mid = n // 2
            return (nums[mid] + nums[mid - 1]) / 2.0
        else:
            return nums[n // 2]  # <--- Fixed here

if __name__ == "__main__":
    solver = Solution()

    nums1 = [1, 3]
    nums2 = [3, 4]
    print(f"Test 1 - Input: {nums1}, {nums2}")
    print(f"Element is : {solver.findMedianSortedArrays(nums1, nums2)}\n")

    num3 = [1,2,3]
    num4 = [4,5,6,7,8,8]
    print(f"Test 1 - Input: {num3}, {num4} ---> if the count is even then answer always in decimal/float VALUE  coming")
    print(f"Element is : {solver.findMedianSortedArrays(num3, num4)}\n")