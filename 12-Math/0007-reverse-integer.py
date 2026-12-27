class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        sign = -1 if x < 0 else 1
        x = abs(x)

        reversed_num = 0
        limit = INT_MAX if sign == 1 else 2**31

        while x > 0:
            digit = x % 10

            if reversed_num > limit // 10:
                return 0

            if reversed_num == limit // 10 and digit > limit % 10:
                return 0

            reversed_num = reversed_num * 10 + digit
            x //= 10

        return sign * reversed_num
