t=int(input())
 
for i in range(t):
    n=int(input())
    s=input()
 
    k=s.count("B")
    c=0
    for i in s:
        if i=="R":
            c+=1
        else:
            k+=c//2
            c=0
 
    k+=c//2
    print(k)