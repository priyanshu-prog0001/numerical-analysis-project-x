import math
e1, e2 = input("f(x) = "), input("f'(x) = ")
f  = lambda x: eval(e1, {"x": x, "math": math})
df = lambda x: eval(e2, {"x": x, "math": math})
x, tol, n = float(input("x0: ")), float(input("Tolerance: ")), int(input("Max iter: "))

for i in range(n):
    x1 = x - f(x) / df(x)
    print(f"Iter {i+1}: x={x1:.6f}, f(x)={f(x1):.6f}")
    if abs(x1 - x) < tol: break
    x = x1
print(f"Root ≈ {x1:.6f}")
