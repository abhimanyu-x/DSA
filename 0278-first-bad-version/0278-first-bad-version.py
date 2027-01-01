# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def bin(self,low,high):
        if low==high:
            return low
        mid=(low+high)//2
        if isBadVersion(mid)==True:
            return self.bin(low,mid)
        else:
            return self.bin(mid+1,high)

    def firstBadVersion(self, n: int) -> int:
        low=1
        high=n
        return self.bin(low,high)
