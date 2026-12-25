class Solution:
    def isSumEqual(self, firstWord: str, secondWord: str, targetWord: str) -> bool:
        alpha="abcdefghijklmnopqrstuvwxyz"
        a=""
        b=""

        for i in firstWord:
            a+=str(alpha.index(i))

        for i in secondWord:
            b+=str(alpha.index(i))

        a=int(a)
        b=int(b)

        c=""
        for i in targetWord:
            c+=str(alpha.index(i))

        c=int(c)

        return a+b==c