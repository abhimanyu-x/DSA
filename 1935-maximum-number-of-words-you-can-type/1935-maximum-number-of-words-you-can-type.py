class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        x=text.split()
        c=len(x)
        for i in x:
            for j in brokenLetters:
                if j in i:
                    c-=1
                    break
        
        return c
