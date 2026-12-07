from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.api.v1.endpoints.executions import _owned_execution
from app.db.session import get_db
from app.models.user import User
from app.schemas import ReportRequest
from app.services.reporting import build_allure, build_pdf

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("/generate")
def generate(body: ReportRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    ex = _owned_execution(db, body.execution_id, user)
    if ex.status in ("queued", "running"):
        raise HTTPException(409, "Execution has not finished yet")
    path = build_pdf(ex) if body.format == "pdf" else build_allure(ex)
    return {"execution_id": ex.id, "format": body.format, "path": path,
            "download_url": f"/api/v1/reports/{ex.id}/download" if body.format == "pdf" else None}


@router.get("/{execution_id}/download")
def download(execution_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    ex = _owned_execution(db, execution_id, user)
    return FileResponse(build_pdf(ex), media_type="application/pdf", filename=f"execution_{ex.id}.pdf")
