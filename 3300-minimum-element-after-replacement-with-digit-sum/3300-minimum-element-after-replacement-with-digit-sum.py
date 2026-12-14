class Solution:
    def sod(self,n):
        s=0
        while n!=0:
            d=n%10
            s+=d
            n=n//10
        
        return s
    def minElement(self, nums: List[int]) -> int:
        k=[]
        for i in nums:
            k.append(self.sod(i))
        
        return min(k)