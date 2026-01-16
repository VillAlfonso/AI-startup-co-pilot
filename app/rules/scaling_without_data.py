from app.rules.base import HeuristicRule
from app.reasoning.output_schema import Finding


class ScalingWithoutDataRule(HeuristicRule):
    name = "scaling_without_data_capacity"
    confidence = 0.65

    def evaluate(self, website_signals, hiring_signals):
        # Only consider if website implies non-trivial complexity
        if website_signals.implied_technical_complexity not in ("medium", "high"):
            return None

        # Trigger if no data roles exist
        if hiring_signals.data_roles > 0:
            return None

        return Finding(
            title="Scaling claims without data capacity",
            evidence=[
                f"Implied technical complexity: {website_signals.implied_technical_complexity}",
                "No data-related roles listed on careers page",
            ],
            implication=(
                "Decisions may be made without adequate observability, "
                "leading to blind scaling, inefficient resource use, "
                "or delayed detection of system issues."
            ),
            confidence=self.confidence,
        )
