class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        c=0
        s=set(allowed)
        for i in words:
            x=0
            for j in i:
                if j in s:
                    x+=1
                else:
                    break
            if x==len(i):
                c+=1
        
        return c