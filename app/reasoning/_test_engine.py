from app.reasoning.engine import analyze_startup

url = "https://stripe.com"

result = analyze_startup(url)

print("WEBSITE SIGNALS")
print(result["website_signals"])
print()

print("HIRING SIGNALS")
print(result["hiring_signals"])
print()

print("FINDINGS")
if not result["findings"]:
    print("(no findings triggered)")
else:
    for f in result["findings"]:
        print(f.title)
        print(f.evidence)
        print(f.implication)
        print(f.confidence)
        print()
