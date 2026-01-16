from bs4 import BeautifulSoup
from urllib.parse import urljoin
from app.extractors.fetch import fetch_html


def extract_text(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")

    # Remove junk
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    return " ".join(soup.stripped_strings)


def find_page(base_url: str, keywords: list[str]) -> str | None:
    html = fetch_html(base_url)
    if not html:
        return None

    soup = BeautifulSoup(html, "html.parser")

    for link in soup.find_all("a", href=True):
        href = link["href"].lower()
        if any(k in href for k in keywords):
            return urljoin(base_url, link["href"])

    return None


def get_pages(base_url: str) -> dict:
    pages = {}

    homepage_html = fetch_html(base_url)
    if homepage_html:
        pages["homepage"] = extract_text(homepage_html)

    about_url = find_page(base_url, ["about"])
    if about_url:
        about_html = fetch_html(about_url)
        if about_html:
            pages["about"] = extract_text(about_html)

    careers_url = find_page(base_url, ["careers", "jobs", "hiring"])
    if careers_url:
        careers_html = fetch_html(careers_url)
        if careers_html:
            pages["careers"] = extract_text(careers_html)

    return pages
