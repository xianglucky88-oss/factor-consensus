from .conditioning import restrict
from .elimination import reduce_factors
from .normalization import normalize
from .schema import collect_axes


def posterior(factors, keep, observed=None):
    factors, keep = tuple(factors), tuple(keep)
    observed = {} if observed is None else observed
    catalog = collect_axes(factors)
    if not observed.keys() <= catalog.keys() or observed.keys() & set(keep):
        raise ValueError('invalid evidence axes')
    return normalize(reduce_factors((restrict(f, observed) for f in factors), keep))
