import type { AnalyticsSummary, Execution, TestCase } from "../types";

const TOKEN_KEY = "bb_token";
export const getToken = () => localStorage.getItem(TOKEN_KEY);
export const setToken = (t: string | null) =>
  t ? localStorage.setItem(TOKEN_KEY, t) : localStorage.removeItem(TOKEN_KEY);

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const token = getToken();
  const res = await fetch(`/api/v1${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...init.headers,
    },
  });
  if (!res.ok) {
    const body = await res.json().catch(() => ({}));
    throw new Error(body.detail ?? `Request failed (${res.status})`);
  }
  return res.json() as Promise<T>;
}

const post = <T,>(path: string, body: unknown) =>
  request<T>(path, { method: "POST", body: JSON.stringify(body) });

export const api = {
  register: (email: string, password: string) => post("/auth/register", { email, password }),
  login: (email: string, password: string) =>
    post<{ access_token: string }>("/auth/login", { email, password }),
  generateTest: (requirement: string, target_url: string, kind: "ui" | "api") =>
    post<TestCase>("/tests/generate", { requirement, target_url, kind }),
  listTests: () => request<TestCase[]>("/tests"),
  runTest: (test_case_id: number, browser = "chrome") =>
    post<Execution>("/executions/run", { test_case_id, browser }),
  listExecutions: () => request<Execution[]>("/executions"),
  getExecution: (id: number) => request<Execution>(`/executions/${id}`),
  summary: () => request<AnalyticsSummary>("/analytics/summary"),
  generateReport: (execution_id: number, format: "pdf" | "allure") =>
    post<{ path: string; download_url: string | null }>("/reports/generate", { execution_id, format }),
};
