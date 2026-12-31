class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        c=0
        k=[]
        for i in word:
            if i.lower() in word and i.upper() in word and i not in k: 
                c+=1
                k.append(i.lower())
                k.append(i.upper())
        
        return c