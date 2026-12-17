class Solution:
    def sortVowels(self, s: str) -> str:
        vow=[]
        cons=[]
        for i in s:
            if i in "AEIOUaeiou":
                vow.append(i)
            else:
                cons.append(i)
        
        vow.sort()
        c=0
        k=[""]*len(s)
        for i in range(len(s)):
            if s[i] not in "AEIOUaeiou":
                k[i]=s[i]
            else:
                k[i]=vow[c]
                c+=1
        
        return "".join(k)