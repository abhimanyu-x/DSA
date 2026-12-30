class Solution:
    def rearrangeString(self, s: str, x: str, y: str) -> str:
        if y>x:
            return "".join(sorted(s,reverse=True))
        else:
            return "".join(sorted(s))