import os
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass

from app.core.config import settings


@dataclass
class RunResult:
    passed: bool
    log: str
    duration: float


def run_script(script: str, browser: str = "chrome") -> RunResult:
    """Execute a generated pytest script and capture its output."""
    start = time.time()
    if settings.EXECUTION_BACKEND == "simulate":
        ok = "assert False" not in script
        log = "SIMULATED RUN\n" + ("1 passed" if ok else "AssertionError: simulated failure")
        return RunResult(ok, log, time.time() - start)

    os.makedirs(settings.ALLURE_RESULTS_DIR, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "test_generated.py")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(script)
        env = {**os.environ, "SELENIUM_GRID_URL": settings.SELENIUM_GRID_URL, "BROWSER": browser}
        try:
            proc = subprocess.run(
                [sys.executable, "-m", "pytest", path, "-q", f"--alluredir={settings.ALLURE_RESULTS_DIR}"],
                capture_output=True, text=True, timeout=300, env=env, cwd=tmp,
            )
            return RunResult(proc.returncode == 0, proc.stdout + proc.stderr, time.time() - start)
        except subprocess.TimeoutExpired:
            return RunResult(False, "TimeoutException: test run exceeded 300s", time.time() - start)
