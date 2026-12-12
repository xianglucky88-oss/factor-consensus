from .conditional_rows import conditional_rows
from .decision import best_actions
from .normalization import normalize
from .projection import project
from .layout import assignments


def value_of_observation(joint, visible, actions):
    """Return the decrease in Bayes risk after learning the visible axis values."""
    visible = tuple(visible)
    targets = tuple(a.name for a in joint.axes if a.name not in visible)
    prior = best_actions(project(joint, targets), actions)[0]
    mass = normalize(project(joint, visible))
    rows = conditional_rows(joint, visible)
    adapted = sum(p * best_actions(rows[row], actions)[0]
                  for row, p in zip(assignments(mass.axes), mass.mass) if p)
    return prior - adapted
