class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        mp={}
        x=97
        for i in key:
            if i in mp or i==" ":
                continue
            else:
                mp[i]=chr(x)
            x+=1
        s=""
        for i in message:
            if i==" ":
                s+=" "
            else:
                s+=mp[i]
        
        return s
