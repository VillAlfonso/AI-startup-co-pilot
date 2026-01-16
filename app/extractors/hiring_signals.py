import re
from app.reasoning.output_schema import HiringSignals


ROLE_PATTERNS = {
    "frontend_roles": [
        r"frontend", r"front[- ]?end", r"react", r"ui engineer",
    ],
    "backend_roles": [
        r"backend", r"back[- ]?end", r"api engineer", r"server",
    ],
    "data_roles": [
        r"data engineer", r"data scientist", r"analytics",
    ],
    "infra_roles": [
        r"devops", r"site reliability", r"sre", r"infrastructure", r"platform",
    ],
    "product_roles": [
        r"product manager", r"product owner",
    ],
}


def count_roles(text: str, patterns: list[str]) -> int:
    count = 0
    for p in patterns:
        count += len(re.findall(p, text, re.IGNORECASE))
    return count


def extract_hiring_signals(pages: dict) -> HiringSignals:
    careers_text = pages.get("careers", "")
    t = careers_text.lower()

    counts = {}
    for role, patterns in ROLE_PATTERNS.items():
        counts[role] = count_roles(t, patterns)

    notable = []

    if counts["frontend_roles"] >= 3 and counts["backend_roles"] == 0:
        notable.append("Frontend-heavy hiring with no backend roles")

    if counts["data_roles"] == 0 and "scale" in t:
        notable.append("Scaling language without data roles")

    return HiringSignals(
        frontend_roles=counts["frontend_roles"],
        backend_roles=counts["backend_roles"],
        data_roles=counts["data_roles"],
        infra_roles=counts["infra_roles"],
        product_roles=counts["product_roles"],
        notable_patterns=notable,
    )
