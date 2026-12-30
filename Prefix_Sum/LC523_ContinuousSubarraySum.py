class Solution:
# This question is tricky because it changes what is being tracked from the previous questions. 
# Usually prefix sum tracks the number of times a remainder occurs but in this case we only care about WHERE the remainder occured. 
# We save each remainder one time at its earliest occurence and then subtract from the current position when that remainder is found again. 
# This ensures we get a total that is a multiple of k
# If the current location is 2 or more greater than the remainder position, return True
# Time Complexity: O(n)
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        location = {0:-1}
        remainder, mod = 0, 0
        for i in range(len(nums)):
            remainder = remainder + nums[i]
            mod = remainder % k
            if mod not in location:
                location[mod] = i
            elif i - location[mod] >= 2:
                return True
        return False

result = Solution()
input, k = [23, 2, 4, 6 ,7], 6
print(result.checkSubarraySum(input, k))