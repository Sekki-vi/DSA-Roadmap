class Solution:
# Only solution I can come up with. I think its optimal
# Time Complexity: O(n)
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        curr = 0
        for i, num in enumerate(nums):
            if total - num == 2 * curr:
                return i
            curr = curr + num
        return -1

result = Solution()
input = [1, 7, 3, 6, 5, 6]
print(result.pivotIndex(input))