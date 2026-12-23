from collections import Counter

class Solution:
# Brute Force Approach with Counter Class
# Time Complexity: O(n)
    def singleNumber(self, nums: list[int]) -> int:
        count = Counter(nums)
        for key, value in count.items():
            if value == 1:
                return key

# Same thing but without using Counter Class
# Time Complexity: O(n)
    def singleNumber2(self, nums: list[int]) -> int:
        count = {}
        for num in nums:
            count.update({num: count.get(num, 0) + 1})
        for key, value in count.items():
            if value == 1:
                return key

# Using Maths to isolate the single number
# Only works because the question specifically states 
# that every number appears twice except for one
# Time Complexity: O(n)
    def singleNumber3(self, nums: list[int]) -> int:
        return 2 * sum(set(nums)) - sum(nums)

# Using Bit Manipulation to isolate the single number
# Time Complexity: O(n)
    def singleNumber4(self, nums: list[int]) -> int:
        res = 0
        for num in nums:
            res ^= num
        return res

result = Solution()
input = [4,1,2,1,2]
print(result.singleNumber(input))
print(result.singleNumber2(input))
print(result.singleNumber3(input))
print(result.singleNumber4(input))