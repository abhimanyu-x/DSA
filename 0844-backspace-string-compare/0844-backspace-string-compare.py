class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stk1=[]
        for i in s:
            if i=="#":
                if stk1:
                    stk1.pop()
            else:
                stk1.append(i)
        
        stk2=[]
        for i in t:
            if i=="#":
                if stk2:
                    stk2.pop()
            else:
                stk2.append(i)
        
        return stk1==stk2