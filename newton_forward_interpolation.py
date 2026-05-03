n  = int(input("Number of points: "))
xs = list(map(float, input("x values: ").split()))
ys = list(map(float, input("y values: ").split()))
x  = float(input("Interpolate at x: "))

# Build forward difference table
t = [ys[:]]
while len(t[-1]) > 1:
    t.append([t[-1][i+1] - t[-1][i] for i in range(len(t[-1])-1)])

h, u = xs[1]-xs[0], (x-xs[0])/(xs[1]-xs[0])
res, up, fac = t[0][0], 1, 1
for i in range(1, n):
    up *= (u - i + 1); fac *= i
    res += (up / fac) * t[i][0]

print(f"f({x}) ≈ {res:.6f}")
