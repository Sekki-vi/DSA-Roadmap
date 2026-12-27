class NumArray:
    def __init__(self, nums: int) -> int:
        self.nums = nums
        self.totals = {}
        for i, num in enumerate(self.nums):
            self.totals[i] = num + self.totals.get(i - 1, 0)

# Brute Force: just add
# Time Complexity: O(n * q); The function is called q times for this problem. Not once like most other problems
    def sumRange(self, left: int, right: int) -> int:
        return sum(self.nums[left: right + 1])

# PrefixSum: find all totals once and then subtract
# Time Complexity: O(n + q); Still takes O(n) to create the dictionary, 
# but it is done once and only the function is called multiple times, which is O(1), just subtracting
    def sumRange2(self, left: int, right: int) -> int:
        return self.totals[right] - self.totals.get(left - 1, 0)

obj = NumArray([-2, 0, 3, -5, 2, -1])
left, right = [0, 2, 0], [2, 5, 5]

param_0 = obj.sumRange(left[0], right[0])
param_1 = obj.sumRange(left[1], right[1])
param_2 = obj.sumRange(left[2], right[2])
print(param_0, param_1, param_2)

param_0 = obj.sumRange2(left[0], right[0])
param_1 = obj.sumRange2(left[1], right[1])
param_2 = obj.sumRange2(left[2], right[2])
print(param_0, param_1, param_2)