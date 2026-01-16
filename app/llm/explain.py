from typing import List
from app.reasoning.output_schema import Finding


def explain_findings(
    findings: List[Finding],
    website_signals,
    hiring_signals,
) -> List[str]:
    """
    Stubbed LLM explanation layer.

    This function intentionally does NOT call an external LLM.
    It exists to:
    - Define the explanation boundary
    - Preserve the system contract
    - Allow deterministic operation without credentials

    A real LLM can be plugged in later without changing callers.
    """

    explanations = []

    for finding in findings:
        explanation = (
            f"This finding highlights a potential concern related to "
            f"'{finding.title}'. The evidence suggests that "
            f"{', '.join(finding.evidence)}. "
            f"For an early-stage engineering team, this may introduce "
            f"tradeoffs that require attention as the system evolves.\n\n"
            f"(Explanation layer stub — replace with LLM for richer context.)"
        )

        explanations.append(explanation)

    return explanations
