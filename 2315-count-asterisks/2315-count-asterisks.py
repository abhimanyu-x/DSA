class Solution:
    def countAsterisks(self, s: str) -> int:
        x=s.split("|")
        c=0
        for i in range(len(x)):
            if i%2==0:
                c+=x[i].count("*")
        
        return c