from app.ai_engine.llm import complete

_HEURISTICS = [
    ("NoSuchElementException", "A locator no longer matches any element. The UI likely changed; try the self-healing suggestions."),
    ("TimeoutException", "An expected element/condition never appeared in time. Check page load, network, or a stale wait condition."),
    ("StaleElementReferenceException", "The DOM re-rendered between lookup and use. Re-find the element or wait for stability."),
    ("AssertionError", "The application behaved differently than the test expects. Compare expected vs actual in the log."),
    ("WebDriverException", "Browser/Selenium Grid problem. Check SELENIUM_GRID_URL and that a node is available."),
    ("ConnectionError", "The target or the Selenium Grid could not be reached."),
]


def analyze_failure(script: str, log: str) -> str:
    llm = complete(
        "You are a QA lead. Explain the root cause of this test failure in <=120 words, "
        "then give 2-3 concrete fix suggestions.",
        f"TEST SCRIPT:\n{script}\n\nFAILURE LOG:\n{log[-4000:]}",
    )
    if llm:
        return llm
    for needle, explanation in _HEURISTICS:
        if needle in log:
            return f"Likely cause ({needle}): {explanation}"
    return "Could not determine a root cause automatically. Review the execution log for the first error."


def generate_bug_report(title: str, requirement: str, log: str, analysis: str) -> str:
    return (
        f"# Bug: {title}\n\n"
        f"## Expected behaviour\n{requirement}\n\n"
        f"## AI root-cause analysis\n{analysis}\n\n"
        f"## Steps to reproduce\n1. Run the generated test for this requirement.\n2. Observe the failure below.\n\n"
        f"## Log excerpt\n```\n{log[-1500:]}\n```\n"
    )
