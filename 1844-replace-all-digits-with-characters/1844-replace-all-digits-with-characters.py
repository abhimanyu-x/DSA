class Solution:
    def replaceDigits(self, s: str) -> str:
        k=""
        for i in range(len(s)):
            if s[i].isalpha():
                k+=s[i]
            else:
                k+=chr(ord(s[i-1])+int(s[i]))
        
        return k