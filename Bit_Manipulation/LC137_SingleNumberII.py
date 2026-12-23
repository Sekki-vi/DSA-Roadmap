class Solution:
# Brute force using a dictionary
# Time Complexity: O(n)
    def singleNumber(self, nums: list[int]) -> int:
        count = {}
        for num in nums:
            count.update({num: count.get(num, 0) + 1})
        for key, value in count.items():
            if value == 1:
                return key

# Optimal (I think) using math
# Time Complexity: O(n)
    def singleNumber2(self, nums: list[int]) -> int:
        return (3 * sum(set(nums)) - sum(nums)) // 2

result = Solution()
input = [2, 2, 3, 2]
print(result.singleNumber(input))
print(result.singleNumber2(input))