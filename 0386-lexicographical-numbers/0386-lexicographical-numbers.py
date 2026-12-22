class Solution:
    def lexicalOrder(self, n: int) -> list[int]:
        k=[]
        for i in range(1,n+1):
            k.append(i)

        x=list(map(str,k))
        x.sort()
        return list(map(int,x))