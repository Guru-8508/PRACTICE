n = int(input())
a = list(map(int, input().split()))
s = []
p = 0
for x in a:
    if x < 1 or x > n:
        p += 1
    elif x in s:
        p += 1
    else:
        s.append(x)
absent = []
for i in range(1, n + 1):
    if i not in s:
        absent.append(i)
if len(absent) == 0:
    print("Absent: none")
else:
    print("Absent:", *absent)

print("Proxy:", p)