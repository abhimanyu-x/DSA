class Solution:
    def distributeCandies(self, n: int, limit: int) -> int:
        if n<=limit:
            return (n+1)*(n+2)//2
        elif n>limit and n<=2*limit:
            return ((n+2)*(n+1)-3*(n-limit+1)*(n-limit))//2
        elif n>2*limit and n<=3*limit:
            return ((3*limit-n+2)*(3*limit-n+1))//2
        else:
            return 0