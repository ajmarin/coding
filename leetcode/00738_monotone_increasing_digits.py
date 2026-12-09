class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        digits = []
        while n:
            d = n % 10
            if not digits or d <= digits[-1]:
                digits.append(d)
            else:
                digits[:] = [9] * len(digits)
                digits.append(d - 1)
            n //= 10
        ans = 0
        for d in digits[::-1]:
            ans = ans * 10 + d
        return ans
