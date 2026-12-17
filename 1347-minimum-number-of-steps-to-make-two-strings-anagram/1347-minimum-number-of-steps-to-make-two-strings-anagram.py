class Solution:
    def minSteps(self, s: str, t: str) -> int:
        ms={}
        mt={}
        for i in s:
            if i not in ms:
                ms[i]=1
            else:
                ms[i]+=1
        
        for i in t:
            if i not in mt:
                mt[i]=1
            else:
                mt[i]+=1
        
        c=0
        for i in mt:
            if i not in ms:
                c+=mt[i]
            elif mt[i]>ms[i]:
                c+=mt[i]-ms[i]
        
        return c