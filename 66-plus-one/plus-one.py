class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        s=[str(n) for n in digits ]
        char=''.join(s)
        total=str(int(char)+1)
        total=list(total)
        return [int(n) for n in  total]