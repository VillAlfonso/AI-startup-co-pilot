from app.reasoning.engine import analyze_startup

result = analyze_startup("https://stripe.com")

for exp in result.get("explanations", []):
    print("—")
    print(exp)
