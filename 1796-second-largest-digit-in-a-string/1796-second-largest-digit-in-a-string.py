class Solution:
    def secondHighest(self, s: str) -> int:
        k=[]
        for i in s:
            if i.isdigit():
                k.append(int(i))
        
        if k:
            x=max(k)
            while x in k:
                k.remove(x)
            if k:
                return max(k)
            return -1
        return -1