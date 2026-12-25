class Solution:
# Math Approach: create a list with all values, subtract nums and find missing number
# Time Complexity: O(n)
    def missingNumber(self, nums: list[int]) -> int:
        parent = [k for k in range(len(nums) + 1)]
        return sum(parent) - sum(nums)

# Another Math Approach: create a list with all values, subtract nums and find missing number
# Time Complexity: O(n)
    def missingNumber4(self, nums: list[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)

# Brute Force
# Time Complexity: O(n^2)
    def missingNumber2(self, nums: list[int]) -> int:
        for i in range(len(nums) + 1):
            if i not in nums:
                return i

# Faster with a set. Lookup time of "in" in now constant
# Time Complexity: O(n)
    def missingNumber3(self, nums: list[int]) -> int:
        numbers = set(nums)
        for i in range(len(nums) + 1):
            if i not in numbers:
                return i

# Cancel out of everything. Whats left is the missing number
# Time Complexity: O(n)
    def missingNumber5(self, nums: list[int]) -> int:
        res = len(nums)
        for i in range(len(nums)):
            res += i - nums[i]
        return res

result = Solution()
input = [3, 0, 1]
print(result.missingNumber(input))
print(result.missingNumber4(input))
print(result.missingNumber2(input))
print(result.missingNumber3(input))
print(result.missingNumber5(input))