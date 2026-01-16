import requests


def fetch_html(url: str) -> str | None:
    try:
        resp = requests.get(url, timeout=10, headers={
            "User-Agent": "Startup-Intel-Copilot/1.0"
        })
        if resp.status_code == 200:
            return resp.text
    except Exception:
        pass
    return None