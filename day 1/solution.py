import sys
from collections import Counter
f = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
c = Counter(open(f).read().split())
m = c.most_common(4)
t = m[:3]
if len(m) > 3 and m[2][1] == m[3][1]:
    print("tie at 3rd place")
p=1
for n, k in t:
    print(n, "x", k)
    p*=int(n)
print(p)
