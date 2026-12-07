import type { ExecStatus } from "../types";

const colors: Record<ExecStatus, string> = {
  queued: "bg-slate-200 text-slate-700",
  running: "bg-blue-100 text-blue-700",
  passed: "bg-green-100 text-green-700",
  failed: "bg-red-100 text-red-700",
  error: "bg-amber-100 text-amber-700",
};

export default function StatusBadge({ status }: { status: ExecStatus }) {
  return <span className={`px-2 py-0.5 rounded text-xs font-medium ${colors[status]}`}>{status}</span>;
}
