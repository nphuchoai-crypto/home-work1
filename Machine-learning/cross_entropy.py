import math

def binary_cross_entropy(y, y_hat):
    eps = 1e-15
    y_hat = min(1 - eps, max(eps, y_hat))
    L = -(y * math.log(y_hat) + (1-y) * math.log(1 - y_hat))
    return L
print(binary_cross_entropy(1, 0.9))
print(binary_cross_entropy(1, 0.1))
print(binary_cross_entropy(0, 0.1))
print(binary_cross_entropy(1, 0))


   