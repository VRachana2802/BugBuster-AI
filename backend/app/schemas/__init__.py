from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    full_name: str = ""


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    email: EmailStr
    full_name: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class GenerateRequest(BaseModel):
    requirement: str = Field(min_length=5)
    target_url: str = ""
    kind: str = Field(default="ui", pattern="^(ui|api)$")
    title: str = ""


class TestCaseOut(BaseModel):
    __test__ = False
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    requirement: str
    target_url: str
    kind: str
    script: str
    created_at: datetime


class RunRequest(BaseModel):
    test_case_id: int
    browser: str = Field(default="chrome", pattern="^(chrome|firefox|edge)$")


class ExecutionOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    test_case_id: int
    status: str
    browser: str
    log: str
    duration_seconds: float
    analysis: str
    bug_report: str
    created_at: datetime
    finished_at: datetime | None = None


class ReportRequest(BaseModel):
    execution_id: int
    format: str = Field(default="pdf", pattern="^(pdf|allure)$")


class AnalyticsSummary(BaseModel):
    total_tests: int
    total_executions: int
    passed: int
    failed: int
    pass_rate: float
    avg_duration_seconds: float
    flaky_tests: list[int]
    recent_trend: list[dict]
