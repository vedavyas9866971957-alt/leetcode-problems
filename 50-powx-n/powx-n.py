class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0
        o=n
        if n < 0:
            n = -n

        res = 1.0
        while n > 0:
            if n & 1:
                res *= x
            x *= x
            n >>= 1

        return res if o>0 else 1/res