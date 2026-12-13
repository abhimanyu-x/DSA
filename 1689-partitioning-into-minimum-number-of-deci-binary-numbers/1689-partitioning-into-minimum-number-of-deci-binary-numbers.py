class Solution:
    def minPartitions(self, n: str) -> int:
        k=sorted(n)
        return int(k[-1])