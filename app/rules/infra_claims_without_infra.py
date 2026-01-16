from app.rules.base import HeuristicRule
from app.reasoning.output_schema import Finding


class InfraClaimsWithoutInfraRule(HeuristicRule):
    name = "infra_claims_without_infra_capacity"
    confidence = 0.6

    def evaluate(self, website_signals, hiring_signals):
        # Only consider systems that imply serious operational complexity
        if website_signals.implied_technical_complexity != "high":
            return None

        # Trigger only if no infra capacity is visible
        if hiring_signals.infra_roles > 0:
            return None

        return Finding(
            title="Infrastructure complexity without infra capacity",
            evidence=[
                "High implied technical complexity from website signals",
                "No infrastructure / DevOps roles listed on careers page",
            ],
            implication=(
                "Operational reliability, deployment safety, and incident response "
                "may be under-resourced, increasing the risk of outages and "
                "unplanned firefighting as the system scales."
            ),
            confidence=self.confidence,
        )
