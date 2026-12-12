from .normalization import normalize


def total_variation(left, right):
    if left.axes != right.axes:
        raise ValueError('distributions use different coordinates')
    p, q = normalize(left).mass, normalize(right).mass
    return sum(abs(a - b) for a, b in zip(p, q)) / 2
