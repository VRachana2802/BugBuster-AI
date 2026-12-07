import requests

from app.core.config import settings
from app.core.logging import logger

# In-memory feed backing GET /notifications (swap for a DB table when needed).
_FEED: list[dict] = []


def notify(message: str, level: str = "info") -> None:
    _FEED.insert(0, {"message": message, "level": level})
    del _FEED[100:]
    if settings.SLACK_WEBHOOK_URL:
        try:
            requests.post(settings.SLACK_WEBHOOK_URL, json={"text": message}, timeout=5)
        except requests.RequestException as exc:
            logger.warning("Slack notification failed: %s", exc)


def recent(limit: int = 20) -> list[dict]:
    return _FEED[:limit]
