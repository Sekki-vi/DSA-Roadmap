class Solution:
# Prefix Sum: Create a dict of every subarray at total
# The key is to not calculate the target. 
# Instead, keep track of total and subtract every previous subarray when total - k is in sub_num
# Time Complexity O(n)
    def subarraySum(self, nums: list[int], k: int) -> int:
        totals = {0:1}
        total, count = 0, 0
        for num in nums:
            total = total + num
            if total - k in totals:
                count += totals[total - k]
            totals[total] = 1 + totals.get(total, 0)
        return count

result = Solution()
input = [1, 1, -1, 1, 2, 5]
k = 7
print(result.subarraySum(input, k))