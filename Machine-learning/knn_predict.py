import math
def euclidean_distance(a, b):
    total = 0
    for i in range(len(a)):
        total = total + (a[i] - b[i]) ** 2
    d = math.sqrt(total)
    return d

X = [(1, 5), (2, 4), (4, 7), (5, 6), (3, 6)]
y = ["Rớt", "Rớt", "Đậu", "Đậu", "Đậu"]
def knn_predict(X, y, P, k):
    distance = []
    for point, label in zip(X, y):
        d = euclidean_distance(P, point)
        distance.append((d, label))
    sorted_d = sorted(distance)   
    nearest = (sorted_d [:k])
    labels = []
    for d, label in nearest:
        labels.append(label)
    n_dau = labels.count("Đậu")
    n_rot = labels.count("Rớt")
    if n_dau < n_rot:
        return "Rớt"
    else:
        return "Đậu"

print(knn_predict(X, y, (3, 5), 1))   
print(knn_predict(X, y, (3, 5), 3))   
print(knn_predict(X, y, (2, 6), 3))   