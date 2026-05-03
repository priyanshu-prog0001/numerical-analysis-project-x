n = int(input("Number of equations: "))
A = [list(map(float, input(f"Row {i+1} of [A|b]: ").split())) for i in range(n)]

for c in range(n):
    A[c:] = sorted(A[c:], key=lambda r: -abs(r[c]))
    for r in range(c+1, n):
        f = A[r][c] / A[c][c]
        A[r] = [A[r][j] - f * A[c][j] for j in range(n+1)]

x = [0.0] * n
for i in range(n-1, -1, -1):
    x[i] = (A[i][n] - sum(A[i][j] * x[j] for j in range(i+1, n))) / A[i][i]

print("Solution:", {f"x{i+1}": round(x[i], 6) for i in range(n)})
