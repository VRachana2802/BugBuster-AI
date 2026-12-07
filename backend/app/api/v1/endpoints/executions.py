from datetime import datetime, timezone

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from sqlalchemy.orm import Session

from app.ai_engine.failure_analyzer import analyze_failure, generate_bug_report
from app.ai_engine.self_healing import suggest_locator_fixes
from app.api.deps import get_current_user
from app.automation.selenium_runner import run_script
from app.db.session import SessionLocal, get_db
from app.models.execution import Execution
from app.models.test_case import TestCase
from app.models.user import User
from app.schemas import ExecutionOut, RunRequest
from app.services.notifications import notify

router = APIRouter(prefix="/executions", tags=["executions"])


def _execute(execution_id: int) -> None:
    db = SessionLocal()
    try:
        ex = db.get(Execution, execution_id)
        tc = ex.test_case
        ex.status = "running"
        db.commit()

        result = run_script(tc.script, ex.browser)
        ex.log = result.log
        ex.duration_seconds = result.duration
        ex.status = "passed" if result.passed else "failed"
        ex.finished_at = datetime.now(timezone.utc)
        if not result.passed:
            ex.analysis = analyze_failure(tc.script, result.log)
            ex.bug_report = generate_bug_report(tc.title, tc.requirement, result.log, ex.analysis)
            notify(f"Test '{tc.title}' failed (execution #{ex.id})", level="error")
        db.commit()
    except Exception as exc:  # never leave a run stuck in "running"
        db.rollback()
        ex = db.get(Execution, execution_id)
        if ex:
            ex.status, ex.log = "error", str(exc)
            ex.finished_at = datetime.now(timezone.utc)
            db.commit()
    finally:
        db.close()


@router.post("/run", response_model=ExecutionOut, status_code=202)
def run(body: RunRequest, bg: BackgroundTasks, db: Session = Depends(get_db),
        user: User = Depends(get_current_user)):
    tc = db.get(TestCase, body.test_case_id)
    if not tc or tc.owner_id != user.id:
        raise HTTPException(404, "Test case not found")
    ex = Execution(test_case_id=tc.id, browser=body.browser)
    db.add(ex)
    db.commit()
    db.refresh(ex)
    bg.add_task(_execute, ex.id)
    return ex


def _owned_execution(db: Session, execution_id: int, user: User) -> Execution:
    ex = db.get(Execution, execution_id)
    if not ex or ex.test_case.owner_id != user.id:
        raise HTTPException(404, "Execution not found")
    return ex


@router.get("", response_model=list[ExecutionOut])
def list_executions(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return (db.query(Execution).join(TestCase).filter(TestCase.owner_id == user.id)
            .order_by(Execution.id.desc()).limit(100).all())


@router.get("/{execution_id}", response_model=ExecutionOut)
def get_execution(execution_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return _owned_execution(db, execution_id, user)


@router.get("/{execution_id}/analysis")
def get_analysis(execution_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    ex = _owned_execution(db, execution_id, user)
    return {
        "execution_id": ex.id,
        "status": ex.status,
        "analysis": ex.analysis,
        "bug_report": ex.bug_report,
        "healing_suggestions": suggest_locator_fixes(ex.test_case.script, ex.log) if ex.status == "failed" else [],
    }
