class Solution:
    def twoSum(self, nums, target):
        notepad = {}

        for i, num in enumerate(nums):
            need = target - num

            if need in notepad:
                return [notepad[need], i]

            notepad[num] = i

        return []


nums = [2, 7, 11, 15]
target = 9
result = Solution().twoSum(nums, target)
print(result)