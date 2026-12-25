class Solution:
    def passwordStrength(self, password: str) -> int:
        k=set(password)
        s=0
        for i in k:
            if i.islower():
                s+=1
            elif i.isupper():
                s+=2
            elif i.isdigit():
                s+=3
            else:
                s+=5

        return s