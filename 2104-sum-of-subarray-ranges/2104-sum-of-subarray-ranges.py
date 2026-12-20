class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        def solve(arr):
            stack = []
            total = 0
            n = len(arr)

            for i in range(n + 1):
                while stack and (i == n or arr[stack[-1]] <= arr[i]):
                    j = stack.pop()
                    left = stack[-1] if stack else -1
                    total += arr[j] * (j - left) * (i - j)

                stack.append(i) if i < n else None

            return total

        return solve(nums) + solve([-x for x in nums])