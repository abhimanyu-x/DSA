class Solution:
    def isBalanced(self, num: str) -> bool:
        seven=0
        sodd=0
        for i in range(len(num)):
            if i%2==0:
                seven+=int(num[i])
            else:
                sodd+=int(num[i])
        
        if seven==sodd:
            return True
        else:
            return False