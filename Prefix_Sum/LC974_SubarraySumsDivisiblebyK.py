class Solution:
# Optimal using hashmap; the key is to save the remainder the the dict instead of the sum for this question
# Time Complexity: O(n)
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        totals = {0:1}
        total, count = 0, 0
        for num in nums:
            total = total + num
            mod = total % k
            if mod in totals:
                count += totals[mod]
            totals[mod] = 1 + totals.get(mod, 0)
        return count

# Brute Force; Fails Time Limit on LeetCode
# Time Complexity: O(n^2)
    def subarraysDivByK2(self, nums: list[int], k: int) -> int:
        count, total = 0, 0
        for i in range(len(nums)):
            for curr in range(i, len(nums)):
                total += nums[curr]
                if total % k == 0:
                    count += 1
            total = 0
        return count

result = Solution()
nums, k = [4, 5, 0, -2, -3, 1], 5
print(result.subarraysDivByK2(nums, k))