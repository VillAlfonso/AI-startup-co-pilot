from app.reasoning.output_schema import WebsiteSignals


def infer_product_type(text: str) -> str:
    t = text.lower()
    if "developer" in t or "api" in t or "sdk" in t:
        return "dev_tool"
    if "enterprise" in t or "b2b" in t or "teams" in t:
        return "b2b_saas"
    if "consumer" in t or "individuals" in t:
        return "consumer"
    return "unknown"


def infer_target_user(text: str) -> str | None:
    for phrase in ["for founders", "for teams", "for developers"]:
        if phrase in text.lower():
            return phrase.replace("for ", "").title()
    return None


def infer_messaging_maturity(text: str) -> str:
    buzzwords = ["ai-powered", "revolutionary", "next-generation"]
    hits = sum(1 for b in buzzwords if b in text.lower())
    if hits >= 2:
        return "early"
    if hits == 1:
        return "mixed"
    return "clear"


def infer_complexity(text: str) -> str:
    keywords = ["real-time", "distributed", "pipeline", "ml", "infrastructure"]
    hits = sum(1 for k in keywords if k in text.lower())
    if hits >= 3:
        return "high"
    if hits >= 1:
        return "medium"
    return "low"


def build_website_signals(pages: dict) -> WebsiteSignals:
    combined = " ".join(pages.values())

    return WebsiteSignals(
        product_type=infer_product_type(combined),
        target_user=infer_target_user(combined),
        messaging_maturity=infer_messaging_maturity(combined),
        implied_technical_complexity=infer_complexity(combined),
    )
