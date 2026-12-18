class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        x=[i for i in arr if arr.count(i)==1]
        if len(x)<k:
            return ""
        else:
            return x[k-1]