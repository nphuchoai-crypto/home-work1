def mse(y_true, y_pred):
    squared_errors = [(y_t - y_p) ** 2 for y_t, y_p in zip(y_true, y_pred)]
    return sum(squared_errors) / len(squared_errors)

x =  [1, 2, 3]
y_true = [2, 4, 6]

for w in [1, 1.5, 2]:
    y_pred = [w * xi for xi in x]
    print(f"w = {w}, MSE = {mse(y_true, y_pred):.4f}")

