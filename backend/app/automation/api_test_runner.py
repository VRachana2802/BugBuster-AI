import requests


def check_endpoint(url: str, method: str = "GET", expected_status: int = 200,
                   json_body: dict | None = None, timeout: int = 10) -> dict:
    """Minimal REST validation helper used by generated API tests."""
    resp = requests.request(method.upper(), url, json=json_body, timeout=timeout)
    return {
        "url": url,
        "status": resp.status_code,
        "ok": resp.status_code == expected_status,
        "elapsed_ms": int(resp.elapsed.total_seconds() * 1000),
    }
