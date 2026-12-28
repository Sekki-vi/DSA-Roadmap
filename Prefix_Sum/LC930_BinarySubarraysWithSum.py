class Solution:
# Optimal using a hashmap
# Time complexity: O(n)
    def numSubarrayWithSum(self, nums: list[int], goal: int) -> int:
        totals = {0:1}
        total, count = 0, 0
        for num in nums:
            total = total + num
            if total - goal in totals:
                count += totals[total - goal]
            totals[total] = 1 + totals.get(total, 0)
        return count

result = Solution()
input = [1, 0, 1, 0, 1]
k = 2
print(result.numSubarrayWithSum2(input, k))