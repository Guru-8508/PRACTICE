balls = input().split()
s= 0
w = 0
o = 0
l = 0
n = 1
for i in balls:
    if i == "wd" or i == "nb":
        s += 1
        o += 1
    elif i == "w":
        w += 1
        l += 1
    else:
        runs = int(i)
        s += runs
        o += runs
        l += 1
    if l == 6:
        print("Over",n,':', o ,"runs, Score" ,s,"/",w)
        n += 1
        o = 0
        l = 0
if l > 0:
    print("Over",n,':', o ,"runs, Score" ,s,"/",w)