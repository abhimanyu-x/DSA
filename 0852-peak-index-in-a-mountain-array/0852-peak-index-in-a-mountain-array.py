class Solution:
    def lol(self,l,r,arr):
        if l==r:
            return l
        mid=(l+r)//2
        if arr[mid]<arr[mid+1]:
            return self.lol(mid+1,r,arr)
        elif arr[mid]>arr[mid+1]:
            return self.lol(l,mid,arr)
        else:
            return mid
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        return self.lol(0,len(arr)-1,arr)