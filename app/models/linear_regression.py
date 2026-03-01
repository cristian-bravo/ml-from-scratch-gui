def linear_regression_least_squares(xs, ys):
    n = len(xs)
    if n < 2:
        raise ValueError("Se necesitan al menos 2 puntos.")

    x_mean = sum(xs) / n
    y_mean = sum(ys) / n

    num = 0.0
    den = 0.0
    for x, y in zip(xs, ys):
        dx = x - x_mean
        dy = y - y_mean
        num += dx * dy
        den += dx * dx

    if den == 0:
        raise ValueError("Todos los valores de X son iguales.")

    b1 = num / den
    b0 = y_mean - b1 * x_mean
    return b0, b1


def mse_for_line(xs, ys, b0, b1):
    n = len(xs)
    if n == 0:
        raise ValueError("No hay datos.")

    err = 0.0
    for x, y in zip(xs, ys):
        y_hat = b0 + b1 * x
        err += (y - y_hat) ** 2
    return err / n
