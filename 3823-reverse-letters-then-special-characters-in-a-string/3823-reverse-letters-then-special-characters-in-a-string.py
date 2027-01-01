class Solution:
    def reverseByType(self, s: str) -> str:
        a=[]
        b=[]
        for i in s:
            if i.isalpha():
                a.append(i)
            else:
                b.append(i)
        
        a=a[::-1]
        b=b[::-1]
        x=[]
        j=0
        k=0
        for i in range(len(s)):
            if s[i].isalpha():
                x.append(a[j])
                j+=1
            else:
                x.append(b[k])
                k+=1
        
        return "".join(x)
