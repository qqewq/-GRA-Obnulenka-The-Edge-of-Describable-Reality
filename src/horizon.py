import numpy as np
from typing import Any, Set, Callable

class ObnulenkaHorizon:
    """
    A computational model of the Obnulenka horizon for formal systems.
    Given a descriptive framework and a predicate, determines whether a statement
    lies on the horizon (its referent is undefined).
    """
    def __init__(self, framework: Set[str], reference_function: Callable[[str], Any]):
        self.framework = framework
        self.ref = reference_function

    def is_on_horizon(self, statement: str) -> bool:
        """Returns True if the statement's referent is undefined in the framework."""
        try:
            referent = self.ref(statement)
            if referent is None:
                return True
            # If the referent is not in the framework, it's on the horizon
            if isinstance(referent, str) and referent not in self.framework:
                return True
            return False
        except Exception:
            return True

    def horizon_set(self) -> Set[str]:
        """Returns the full set of statements that lie on the horizon."""
        return {s for s in self.framework if self.is_on_horizon(s)}
