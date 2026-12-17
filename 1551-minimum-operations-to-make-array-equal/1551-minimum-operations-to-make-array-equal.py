class Solution:
    def minOperations(self, n: int) -> int:
        a=[]
        for i in range(n):
            a.append(2*i+1)
        
        t=a[len(a)//2]

        s=0
        for i in a:
            s+=abs(t-i)
        
        return s//2