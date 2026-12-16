class Solution:
    def findMatrix(self, nums: list[int]) -> list[list[int]]:
        x=list(set(nums))
        k=[]
        k.append(x)
        mp={}
        for i in nums:
            if i not in mp:
                mp[i]=1
            else:
                mp[i]+=1

        for i in mp:
            mp[i]-=1

        mp={i:v for i,v in mp.items() if v>0}

        while mp:
            a=[]
            for i in mp:
                a.append(i)
                mp[i]-=1

            k.append(a)
            mp={i:v for i,v in mp.items() if v>0}

        return k