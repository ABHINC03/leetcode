import sys
class Solution:
    def addToArrayForm(self, num: list[int], k: int) -> list[int]:
        sys.set_int_max_str_digits(0)
        num=[str(n) for n in num ]
        num=int(''.join(num))
        num=num+k
        return [int(n) for n in str(num)]