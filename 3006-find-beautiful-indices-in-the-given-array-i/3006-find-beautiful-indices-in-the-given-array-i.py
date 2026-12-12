from bisect import bisect_left
class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        a1=[]
        pos1=0
        while True:
            x=s.find(a,pos1)
            if x==-1:
                break
            a1.append(x)
            pos1=x+1
        b1=[]
        pos2=0
        while True:
            x=s.find(b,pos2)
            if x==-1:
                break
            b1.append(x)
            pos2=x+1

        ans=[]
        for i in a1:
            x=bisect_left(b1,i-k)
            if x<len(b1) and b1[x]<=i+k:
                ans.append(i)

        return ans

        
        

