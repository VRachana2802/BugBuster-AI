import json
import os

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from app.core.config import settings
from app.models.execution import Execution


def build_pdf(ex: Execution) -> str:
    os.makedirs(settings.PDF_REPORTS_DIR, exist_ok=True)
    path = os.path.join(settings.PDF_REPORTS_DIR, f"execution_{ex.id}.pdf")
    c = canvas.Canvas(path, pagesize=A4)
    y = 800
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, f"BugBuster AI - Execution #{ex.id}")
    c.setFont("Helvetica", 10)
    lines = [f"Status: {ex.status}", f"Browser: {ex.browser}", f"Duration: {ex.duration_seconds:.2f}s", "",
             "AI analysis:", *(ex.analysis or "n/a").splitlines(), "", "Log:", *(ex.log or "").splitlines()[-40:]]
    for line in lines:
        y -= 14
        if y < 50:
            c.showPage()
            c.setFont("Helvetica", 10)
            y = 800
        c.drawString(50, y, line[:110])
    c.save()
    return path


def build_allure(ex: Execution) -> str:
    os.makedirs(settings.ALLURE_RESULTS_DIR, exist_ok=True)
    path = os.path.join(settings.ALLURE_RESULTS_DIR, f"execution-{ex.id}-result.json")
    status = "passed" if ex.status == "passed" else "failed"
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"uuid": f"exec-{ex.id}", "name": f"Execution {ex.id}", "status": status,
                   "statusDetails": {"message": ex.analysis}}, fh)
    return path
