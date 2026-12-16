class Solution:
    def digit(self,n):
        a=[]
        while n!=0:
            d=n%10
            a.append(d)
            n=n//10
        return a[::-1]
    def separateDigits(self, nums: list[int]) -> list[int]:
        k=[]
        for i in nums:
            k.extend(self.digit(i))
        
        return k