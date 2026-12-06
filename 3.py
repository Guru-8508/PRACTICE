n = int(input())
lines = [int(input()) for i in range(n)]
a = 0
for j in lines:
    a = 0
    while str(j)!= str(j)[::-1]:
        j+=1
        a+=1
    print(j,a)    
