from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.ai_engine.test_generator import generate_test_script
from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.test_case import TestCase
from app.models.user import User
from app.schemas import GenerateRequest, TestCaseOut

router = APIRouter(prefix="/tests", tags=["tests"])


@router.post("/generate", response_model=TestCaseOut, status_code=201)
def generate(body: GenerateRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    script = generate_test_script(body.requirement, body.target_url, body.kind)
    tc = TestCase(owner_id=user.id, title=body.title or body.requirement[:80], requirement=body.requirement,
                  target_url=body.target_url, kind=body.kind, script=script)
    db.add(tc)
    db.commit()
    db.refresh(tc)
    return tc


@router.get("", response_model=list[TestCaseOut])
def list_tests(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return db.query(TestCase).filter(TestCase.owner_id == user.id).order_by(TestCase.id.desc()).all()


@router.get("/{test_id}", response_model=TestCaseOut)
def get_test(test_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    tc = db.get(TestCase, test_id)
    if not tc or tc.owner_id != user.id:
        raise HTTPException(404, "Test case not found")
    return tc
