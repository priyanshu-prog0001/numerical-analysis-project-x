import math
f = lambda x: eval(input("f(x) = "), {"x": x, "math": math})
a, b = float(input("a: ")), float(input("b: "))
tol, n = float(input("Tolerance: ")), int(input("Max iter: "))

for i in range(n):
    m = (a + b) / 2
    print(f"Iter {i+1}: mid={m:.6f}, f(mid)={f(m):.6f}")
    if abs(f(m)) < tol: break
    if f(a) * f(m) < 0: b = m
    else: a = m
print(f"Root ≈ {m:.6f}")
