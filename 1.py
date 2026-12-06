c = int(input())
n = int(input())
w = list(map(int, input().split()))
a = 0
t = 0
for i in w:
    if t + i > c:
        break
    t += i
    a += 1
if a == n:
    print("ALL IN", t)
else:
    print(a, t, "WAITING", n - a)
