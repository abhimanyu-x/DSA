class Solution:
    def ap(self,a):
        a.sort()
        d=a[1]-a[0]
        for i in range(len(a)-1):
            if a[i+1]-a[i]!=d:
                return False
        return True
    def checkArithmeticSubarrays(self, nums: list[int], l: list[int], r: list[int]) -> list[bool]:
        k=[]
        for i in range(len(l)):
            k.append(self.ap(nums[l[i]:r[i]+1]))
        return k
        