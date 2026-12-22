class Solution:
# Brute Force Approach
# Time Complexity: O(n^2)
    def twoSumBF(self, nums: list[int], target: int) -> list[int]:
        for i, num in enumerate(nums):
            for i2, num2 in enumerate(nums):
                if num + num2 == target and i != i2:
                    return [i, i2]

# Optimized Approach
# Time Complexity: O(n)
    def twoSumOpt(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            if (target - num) in seen:
                return [seen[target - num], i]
            seen[num] = i

# Two-Pointer Approach (if sorting is an option and new indexes are accepted)
# Time Complexity: O(n log(n))
    def twoSumTP(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        left, right = 0, len(nums) - 1
        while right > left:
            if nums[left] + nums[right] == target:
                return [left, right]
            if nums[left] + nums[right] > target:
                right = right - 1
            if nums[left] + nums[right] < target:
                left = left + 1

            

result = Solution()
print(result.twoSumBF([2,7,11,15], 9))
print(result.twoSumOpt([2,7,11,15], 9))

# Same logic but doesn't pass this particular case, because sorting changes the indexes. Still good to know
print(result.twoSumTP([2,7,11,15], 9))