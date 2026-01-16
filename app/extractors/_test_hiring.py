from app.extractors.pages import get_pages
from app.extractors.hiring_signals import extract_hiring_signals

url = "https://stripe.com"

pages = get_pages(url)
signals = extract_hiring_signals(pages)

print(signals)
