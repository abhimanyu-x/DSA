class Solution:
    def partitionString(self, s: str) -> int:
        x=set()
        c=1
        for i in s:
            if i in x:
                c+=1
                x.clear()
            
            x.add(i)
        
        return c