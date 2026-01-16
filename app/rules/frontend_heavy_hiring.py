from app.rules.base import HeuristicRule
from app.reasoning.output_schema import Finding


class FrontendHeavyHiringRule(HeuristicRule):
    name = "frontend_heavy_hiring"
    confidence = 0.7

    def evaluate(self, website_signals, hiring_signals):
        fe = hiring_signals.frontend_roles
        be = hiring_signals.backend_roles

        if fe >= 3 and be == 0:
            return Finding(
                title="Backend capacity risk",
                evidence=[
                    f"{fe} frontend roles listed",
                    "0 backend roles listed",
                ],
                implication=(
                    "Frontend delivery may outpace backend capacity, "
                    "leading to blocked features, rushed APIs, or quality regressions."
                ),
                confidence=self.confidence,
            )

        return None
