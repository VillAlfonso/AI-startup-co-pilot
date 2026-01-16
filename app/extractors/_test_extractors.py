from app.extractors.pages import get_pages
from app.extractors.website_signals import build_website_signals

url = "https://stripe.com"

pages = get_pages(url)
signals = build_website_signals(pages)

print(signals)
