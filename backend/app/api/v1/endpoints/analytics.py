from collections import defaultdict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.execution import Execution
from app.models.test_case import TestCase
from app.models.user import User
from app.schemas import AnalyticsSummary
from app.services.notifications import recent

router = APIRouter(tags=["analytics"])


@router.get("/analytics/summary", response_model=AnalyticsSummary)
def summary(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    tests = db.query(TestCase).filter(TestCase.owner_id == user.id).all()
    execs = (db.query(Execution).join(TestCase).filter(TestCase.owner_id == user.id)
             .order_by(Execution.id).all())
    finished = [e for e in execs if e.status in ("passed", "failed")]
    passed = sum(1 for e in finished if e.status == "passed")

    by_test: dict[int, set[str]] = defaultdict(set)
    for e in finished:
        by_test[e.test_case_id].add(e.status)
    flaky = [tid for tid, statuses in by_test.items() if len(statuses) > 1]  # both pass & fail seen

    by_day: dict[str, dict] = defaultdict(lambda: {"passed": 0, "failed": 0})
    for e in finished:
        by_day[e.created_at.date().isoformat()][e.status] += 1

    return AnalyticsSummary(
        total_tests=len(tests),
        total_executions=len(execs),
        passed=passed,
        failed=len(finished) - passed,
        pass_rate=round(passed / len(finished) * 100, 1) if finished else 0.0,
        avg_duration_seconds=round(sum(e.duration_seconds for e in finished) / len(finished), 2) if finished else 0.0,
        flaky_tests=flaky,
        recent_trend=[{"date": d, **v} for d, v in sorted(by_day.items())][-14:],
    )


@router.get("/notifications")
def notifications(_: User = Depends(get_current_user)):
    return recent()
