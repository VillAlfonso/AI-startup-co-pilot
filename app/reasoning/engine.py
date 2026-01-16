from app.extractors.pages import get_pages
from app.extractors.website_signals import build_website_signals
from app.extractors.hiring_signals import extract_hiring_signals
from app.rules.runner import run_rules
from app.llm.explain import explain_findings


def analyze_startup(url: str):
    # 1. Extract pages
    pages = get_pages(url)

    # 2. Build signals
    website_signals = build_website_signals(pages)
    hiring_signals = extract_hiring_signals(pages)

    # 3. Run heuristic rules
    findings = run_rules(website_signals, hiring_signals)

    explanations = explain_findings(
    findings,
    website_signals,
    hiring_signals,
)

    return {
        "website_signals": website_signals,
        "hiring_signals": hiring_signals,
        "findings": findings,
        "explanations": explanations,
    }
