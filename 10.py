n = int(input())
a = list(map(int, input().split()))
t = sum(a)
if t % n != 0:
    print(-1)
else:
    av = t // n
    b = 0
    m = 0
    for i in range(n - 1):
        b = b + a[i] - av
        m = m + abs(b)
    print(m)