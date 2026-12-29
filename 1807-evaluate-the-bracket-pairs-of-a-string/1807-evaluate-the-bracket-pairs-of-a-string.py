class Solution:
    def evaluate(self, s: str, knowledge: list[list[str]]) -> str:
        mp={}
        for i in knowledge:
            mp[i[0]]=i[1]
        fl=False
        x=""
        ans=""
        for i in s:
            if i=="(":
                fl=True
                x=""
            elif i==")":
                if x in mp:
                    ans+=mp[x]
                else:
                    ans+="?"
                fl=False
            elif fl:
                x+=i
            else:
                ans+=i
        
        return ans
        
        