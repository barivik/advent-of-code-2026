from collections import Counter
e = "57 57 55 57 76 78 57 45 43 78 43 76 43 78 57 45 57 76 43 43 76".split()
def test_example():
    t = Counter(e).most_common(3)
    p = 1
    for n, k in t:
        p *= int(n)
    assert p == 186276
