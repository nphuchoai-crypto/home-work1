x = [200, 150, 240, 250]
y = [400, 350, 500, 550]
def mse(y_true, y_pred):
    squared_errors = [(y_t - y_p) ** 2 for y_t, y_p in zip(y_true, y_pred)]
    return sum(squared_errors) / len(squared_errors)

def gradient(w):
    y_t = [w * xi for xi in x]
    errors = [(yi - y_p) for yi, y_p in zip(y, y_t)]
    total = sum([(xi * e_r) for xi, e_r in zip(x, errors)]) 
    return (total * -2) / len(x)
    
w = 0
lr = 1e-5
for step in range(1,7):
    g = gradient(w)
    w_new = w -lr * g
    w = w_new
    y_pred = [w_new * xi for xi in x]
    loss = mse(y, y_pred)
    print(f" {step} w:{w} , g:{g}, và loss:{loss}")
