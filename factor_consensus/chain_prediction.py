from .chain_model import stochastic


def predict(initial, transitions):
    """Return the initial and each propagated finite-state marginal."""
    current = tuple(initial)
    size = len(current)
    current = stochastic(current, size)
    result = [current]
    for matrix in transitions:
        rows = tuple(stochastic(row, size) for row in matrix)
        if len(rows) != size:
            raise ValueError('transition has the wrong number of rows')
        current = tuple(sum(weight * row[col] for weight, row in zip(current, rows)) for col in range(size))
        result.append(current)
    return tuple(result)
