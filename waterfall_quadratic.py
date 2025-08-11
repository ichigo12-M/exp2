import math

# Step 1: Hard-coded inputs
a = 1
b = -5
c = 6

# Step 2: Calculate discriminant
d = b**2 - 4*a*c

# Step 3: Check and compute roots
if d > 0:
    root1 = (-b + math.sqrt(d)) / (2*a)
    root2 = (-b - math.sqrt(d)) / (2*a)
    print(f"Two real roots: {root1:.2f} and {root2:.2f}")
elif d == 0:
    root = -b / (2*a)
    print(f"One real root: {root:.2f}")
else:
    real = -b / (2*a)
    imag = math.sqrt(abs(d)) / (2*a)
    print(f"Complex roots: {real:.2f} ± {imag:.2f}i")

