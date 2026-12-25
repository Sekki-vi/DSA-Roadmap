class solution:
# Brute force approach; Increment form 0 to n and convert to binary for each. Sum and append to result
# Time Complexity: O(n log(n))
    def countBits(self, n: int) -> list[int]:
        start, curr, num, result = 0, n, [], []
        while start <= n:
            curr = start
            while curr != 0:
                if curr % 2 == 1:
                    num.append(1)
                else:
                    num.append(0)
                curr = curr // 2
            result.append(sum(num))
            num = []
            start += 1
        return result

# Optimal Approach: Dynamic Programming
# Time Complexity: O(n)
    def countBits2(self, n: int) -> list[int]:
        reset, result = 1, [0] * (n + 1)
        for i in range(1, n + 1):
            if reset * 2 == i:
                reset = i
            result[i] = result[i - reset] + 1
        return result

result = solution()
input = 32
print(result.countBits(input))
print(result.countBits2(input))
        