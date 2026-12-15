def dist2(p, q):
    d = 0
    for a,b in zip(p,q):
        d = d + (a - b) ** 2
    return d

def mean_point(points):
    means = []
    for col in zip(*points):
        x_mean = sum(col) / len(points)
        means.append(x_mean)
    return tuple(means)
   
def assign(X, centroids):
    labels = []
    for p in X:
        d_c = [dist2(p, c) for c in centroids]
        d_c_min = min(d_c)
        vi_tri = d_c.index(d_c_min)
        labels.append(vi_tri)
    return labels

def update_centroids(X, labels, k, old_centroids):
    c_new = []
    for j in range(k):
        group = []
        for p, lab in zip(X, labels):
            if lab == j:
                group.append(p)
        if len(group) == 0:
            group.append(old_centroids[j])        
        mp_group = mean_point(group)
        c_new.append(mp_group)
    return c_new

def kmeans(X, init_centroids, max_iter=100):
    k = len(init_centroids)
    centroids = init_centroids
    for i in range(max_iter):
        labels = assign(X, centroids)
        centroids_new = update_centroids(X, labels, k, centroids)
        if centroids == centroids_new:
            break
        else:
            centroids = centroids_new
        print(i, centroids)
    return centroids, labels

X = [(1,1), (2,1), (1,2), (5,4), (6,5), (5,5)]
centroids, labels = kmeans(X, [(1,1), (100,100)])
print(centroids)
print(labels)
