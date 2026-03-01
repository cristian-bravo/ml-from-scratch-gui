import math


def euclidean_distance(x1, y1, x2, y2):
    return math.sqrt((x1 - x2)**2 + (y1 - y2)**2)


def knn_predict(train_points, query_point, k):
    if k <= 0:
        raise ValueError("K debe ser mayor que 0.")
    if k > len(train_points):
        raise ValueError("K es mayor que el número de datos.")

    qx, qy = query_point

    distances = []
    for x, y, label in train_points:
        d = euclidean_distance(x, y, qx, qy)
        distances.append((d, label))

    distances.sort(key=lambda t: t[0])
    neighbors = distances[:k]

    votes = {}
    dist_sum = {}

    for d, label in neighbors:
        votes[label] = votes.get(label, 0) + 1
        dist_sum[label] = dist_sum.get(label, 0) + d

    max_vote = max(votes.values())
    top_labels = [lab for lab, v in votes.items() if v == max_vote]

    if len(top_labels) == 1:
        return top_labels[0]

    best_label = None
    best_avg = float("inf")

    for lab in top_labels:
        avg = dist_sum[lab] / votes[lab]
        if avg < best_avg:
            best_avg = avg
            best_label = lab

    return best_label
