from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Axis:
    """A named finite variable with a caller-defined state order."""
    name: str
    states: tuple[str, ...]

    def __post_init__(self):
        if not self.name or not self.states or len(set(self.states)) != len(self.states):
            raise ValueError('axis must have a name and distinct states')
