from app.rules.runner import run_rules
from app.reasoning.output_schema import WebsiteSignals, HiringSignals

website = WebsiteSignals(
    product_type="b2b_saas",
    target_user="Founders",
    messaging_maturity="mixed",
    implied_technical_complexity="medium",
)

hiring = HiringSignals(
    frontend_roles=3,
    backend_roles=0,
    data_roles=0,
    infra_roles=0,
    product_roles=1,
    notable_patterns=["Frontend-heavy hiring"],
)

findings = run_rules(website, hiring)

for f in findings:
    print(f.title)
    print(f.evidence)
    print(f.implication)
    print(f.confidence)
