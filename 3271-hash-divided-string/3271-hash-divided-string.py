class Solution:
    def stringHash(self, s: str, k: int) -> str:
        x=[]
        mp={chr(i):i-97 for i in range(97,123)}
        for i in range(0,len(s),k):
            x.append(s[i:i+k])
        
        res=""
        for i in x:
            s=0
            for j in i:
                s+=mp[j]
            
            a=chr((s%26)+97)
            res+=a
        
        return res