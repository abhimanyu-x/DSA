class Solution:
    def minMaxDifference(self, num: int) -> int:
        s=str(num)
        k=""
        x=""
        for i in range(len(s)):
            if s[i]!="9":
                k=s[i]
                break
        for i in range(len(s)):
            if s[i]!="0":
                x=s[i]
                break
        
        if k!="":
            a=s.replace(k,"9")
        else:
            a=s
        b=s.replace(x,"0")
        return int(a)-int(b)
