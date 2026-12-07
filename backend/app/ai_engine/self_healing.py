import re

from app.ai_engine.llm import complete

_LOCATOR_RE = re.compile(r'By\.(ID|CSS_SELECTOR|XPATH|NAME|CLASS_NAME),\s*["\']([^"\']+)["\']')


def broken_locator_from_log(log: str) -> str | None:
    m = re.search(r'Unable to locate element: (\{.*?\})', log) or re.search(r'selector["\']?:\s*["\']([^"\']+)', log)
    return m.group(1) if m else None


def suggest_locator_fixes(script: str, log: str, page_html: str = "") -> list[dict]:
    """Return suggestions of the form {"old": ..., "new": ..., "reason": ...}.

    Falls back to generic robustness tips when the LLM is unavailable."""
    locators = _LOCATOR_RE.findall(script)
    llm = complete(
        "Suggest more resilient Selenium locators (prefer data-testid, id, aria labels). "
        "Reply as lines: OLD => NEW :: reason",
        f"Locators: {locators}\nLog:\n{log[-2000:]}\nHTML:\n{page_html[:4000]}",
    )
    suggestions: list[dict] = []
    if llm:
        for line in llm.splitlines():
            if "=>" in line:
                old, rest = line.split("=>", 1)
                new, _, reason = rest.partition("::")
                suggestions.append({"old": old.strip(), "new": new.strip(), "reason": reason.strip()})
        if suggestions:
            return suggestions
    for kind, value in locators:
        if kind == "XPATH" and value.startswith("/"):
            suggestions.append({"old": value, "new": "[data-testid='...']",
                                "reason": "Absolute XPath is brittle; use a stable attribute."})
        elif kind == "CLASS_NAME":
            suggestions.append({"old": value, "new": f"[data-testid='{value}']",
                                "reason": "Class names change with styling; prefer data-testid."})
    return suggestions
