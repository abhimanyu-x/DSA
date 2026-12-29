t=int(input())
 
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    
    c=0
    for i in range(len(a)):
        for j in range(i):
            k=a[i]-a[j]
            if k in a[:i]:
                c+=1
                break
    
    print(c)
                
    