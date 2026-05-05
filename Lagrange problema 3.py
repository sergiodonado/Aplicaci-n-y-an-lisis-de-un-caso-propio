def lagrange(xi, x, y):
    total = 0
    n = len(x)

    for i in range(n):
        term = y[i]
        for j in range(n):
            if j != i:
                term *= (xi - x[j]) / (x[i] - x[j])
        total += term

    return total

x = [1, 2, 4]
y = [2, 3, 7]

print("Resultado en x=3:", lagrange(3, x, y))