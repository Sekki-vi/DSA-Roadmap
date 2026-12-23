class Solution:
# Convert to binary and then sum a list
# Time Complexity: O(log(n)) as a general function. 
# This question has a constraint for 32-bit inputs so it will run at most 32 times which makes it O(1) in that sense
    def hammingWeight(self, n: int) -> int:
        num, curr = [], n
        while curr != 0:
            if curr % 2 == 1:
                num.append(1)
            else:
                num.append(0)
            curr = curr // 2
        return sum(num)

# Uses bitwise operation. & compares binary values and return 1 if last digit is 1
# Time Complexity: O(1), runs exactly 32 times and does not grow with n
    def hammingWeight2(self, n: int) -> int:
        result = 0
        for i in range(32):
            if (n >> i) & 1:
                result = result + 1
        return result

result = Solution()
input = 11
print(result.hammingWeight(input))
print(result.hammingWeight2(input))