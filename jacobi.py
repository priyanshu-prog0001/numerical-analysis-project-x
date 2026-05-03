n = int(input("Number of equations: "))
A = [list(map(float, input(f"Row {i+1} of A: ").split())) for i in range(n)]
b = list(map(float, input("b: ").split()))
x = list(map(float, input("Initial guess x0: ").split()))
tol, itr = float(input("Tolerance: ")), int(input("Max iter: "))

for k in range(itr):
    xn = [(b[i] - sum(A[i][j]*x[j] for j in range(n) if j!=i)) / A[i][i] for i in range(n)]
    print(f"Iter {k+1}:", [round(v,6) for v in xn])
    if all(abs(xn[i]-x[i]) < tol for i in range(n)): break
    x = xn
print("Solution:", {f"x{i+1}": round(xn[i],6) for i in range(n)})
