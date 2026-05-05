# Metodo de Thomas (Sistema Tridiagonal)

a = [0, -1, -1]
b = [4, 4, 4]
c = [-1, -1, 0]
d = [15, 10, 10]

n = len(d)

# Eliminacion hacia adelante
for i in range(1, n):
    m = a[i] / b[i-1]
    b[i] = b[i] - m * c[i-1]
    d[i] = d[i] - m * d[i-1]

# Sustitucion hacia atras
x = [0]*n
x[-1] = d[-1] / b[-1]

for i in range(n-2, -1, -1):
    x[i] = (d[i] - c[i]*x[i+1]) / b[i]

print("Solución:", x)