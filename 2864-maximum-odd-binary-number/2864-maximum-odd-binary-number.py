class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        x=list(s)
        x.sort(reverse=True)
        x.pop(0)
        x.append("1")
        return "".join(x)