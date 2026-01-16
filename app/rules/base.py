from abc import ABC, abstractmethod
from typing import Optional
from app.reasoning.output_schema import Finding



class HeuristicRule(ABC):
    """
    Base class for all heuristic rules.
    Rules observe signals and MAY emit a Finding.
    """

    name: str = "unnamed_rule"
    confidence: float = 0.5

    @abstractmethod
    def evaluate(self, website_signals, hiring_signals) -> Optional[Finding]:
        """
        Return a Finding if the rule triggers, else None.
        """
        pass
