export interface TestCase {
  id: number;
  title: string;
  requirement: string;
  target_url: string;
  kind: "ui" | "api";
  script: string;
  created_at: string;
}

export type ExecStatus = "queued" | "running" | "passed" | "failed" | "error";

export interface Execution {
  id: number;
  test_case_id: number;
  status: ExecStatus;
  browser: string;
  log: string;
  duration_seconds: number;
  analysis: string;
  bug_report: string;
  created_at: string;
  finished_at: string | null;
}

export interface AnalyticsSummary {
  total_tests: number;
  total_executions: number;
  passed: number;
  failed: number;
  pass_rate: number;
  avg_duration_seconds: number;
  flaky_tests: number[];
  recent_trend: { date: string; passed: number; failed: number }[];
}
