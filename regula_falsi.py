import math
expr = input("f(x) = ")
f = lambda x: eval(expr, {"x": x, "math": math})
a, b = float(input("a: ")), float(input("b: "))
tol, n = float(input("Tolerance: ")), int(input("Max iter: "))

for i in range(n):
    c = (a * f(b) - b * f(a)) / (f(b) - f(a))
    print(f"Iter {i+1}: c={c:.6f}, f(c)={f(c):.6f}")
    if abs(f(c)) < tol: break
    if f(a) * f(c) < 0: b = c
    else: a = c
print(f"Root ≈ {c:.6f}")
