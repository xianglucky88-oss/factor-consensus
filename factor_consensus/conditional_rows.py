from .conditioning import restrict
from .layout import assignments
from .normalization import normalize
from .schema import positions


def conditional_rows(factor, given):
    """Build conditional distributions, carrying unsupported parent rows as None."""
    given = tuple(given)
    axes = tuple(factor.axes[i] for i in positions(factor.axes, given))
    result = {}
    for parents in assignments(axes):
        row = restrict(factor, dict(zip(given, parents)))
        result[parents] = normalize(row) if any(row.mass) else None
    return result
