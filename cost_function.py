
x = [1, 2, 3, 4]
y = [3, 4, 6, 7]
w1 = 0.0
w0 = 0.0
alpha = 0.1
m = len(x)


f_x = [w1 * xi + w0 for xi in x]

cost = (1 / (2 * m)) * sum((f_xi - yi) ** 2 for f_xi, yi in zip(f_x, y))


dj_dw0 = (1 / m) * sum(f_xi - yi for f_xi, yi in zip(f_x, y))


dj_dw1 = (1 / m) * sum((f_xi - yi) * xi for f_xi, yi, xi in zip(f_x, y, x))

print(f"Predictions f(x): {f_x}")
print(f"Initial Cost J: {cost}")
print(f"dj/dw0 (gradient for w0): {dj_dw0}")
print(f"dj/dw1 (gradient for w1): {dj_dw1}")