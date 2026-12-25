class Solution:
# Brute force: convert to binary, reverse, conver back to decimal
# Time Complexity: O(1)
    def reverseBits(self, n: int) -> int:
        curr, reverse = n, []
        for i in range(32):
            if curr % 2 == 1:
                reverse.append(1)
            else:
                reverse.append(0)
            curr = curr // 2
        reverse.reverse()
        result = 0
        for i, bit in enumerate(reverse):
            result += bit * (2 ** i)
        return result

# Optimal Bitwise Operations: reverse the binary and the interger changes accordingly
# Time Complexity: O(1)
    def reverseBits2(self, n: int) -> int:
        res = 0
        for i in range(32):
            res = (res << 1) | (n & 1)
            n >>= 1
        return res

result = Solution()
input = 43261596
print(result.reverseBits(input))
print(result.reverseBits2(input))