class Solution:
    def sod(self,n):
        s=0
        while n!=0:
            d=n%10
            s+=d
            n=n//10
        return s
    def differenceOfSum(self, nums: list[int]) -> int:
        x=sum(nums)
        y=0
        for i in nums:
            y+=self.sod(i)
        
        return abs(x-y)