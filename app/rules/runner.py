from typing import List
from app.rules.frontend_heavy_hiring import FrontendHeavyHiringRule
from app.rules.scaling_without_data import ScalingWithoutDataRule
from app.rules.infra_claims_without_infra import InfraClaimsWithoutInfraRule


RULES = [
    FrontendHeavyHiringRule(),
    ScalingWithoutDataRule(),
    InfraClaimsWithoutInfraRule(),
]


def run_rules(website_signals, hiring_signals) -> List:
    findings = []

    for rule in RULES:
        result = rule.evaluate(website_signals, hiring_signals)
        if result:
            findings.append(result)

    return findings
