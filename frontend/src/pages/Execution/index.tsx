import { Fragment, useState } from "react";
import StatusBadge from "../../components/StatusBadge";
import { useAsync } from "../../hooks/useAsync";
import { api } from "../../services/api";

export default function Executions() {
  const { data, error } = useAsync(api.listExecutions, 3000);
  const [open, setOpen] = useState<number | null>(null);
  if (error) return <p className="text-red-600">{error}</p>;
  return (
    <div className="space-y-4">
      <h2 className="text-2xl font-bold">Execution History</h2>
      <table className="w-full bg-white rounded-xl shadow text-sm">
        <thead className="text-left text-slate-500">
          <tr><th className="p-3">#</th><th>Test</th><th>Browser</th><th>Status</th><th>Duration</th></tr>
        </thead>
        <tbody>
          {data?.map((e) => (
            <Fragment key={e.id}>
              <tr className="border-t cursor-pointer" onClick={() => setOpen(open === e.id ? null : e.id)}>
                <td className="p-3">{e.id}</td><td>{e.test_case_id}</td><td>{e.browser}</td>
                <td><StatusBadge status={e.status} /></td><td>{e.duration_seconds.toFixed(1)}s</td>
              </tr>
              {open === e.id && (
                <tr key={`${e.id}-d`}>
                  <td colSpan={5} className="p-3 bg-slate-50">
                    {e.analysis && <p className="mb-2"><b>AI analysis:</b> {e.analysis}</p>}
                    <pre className="text-xs overflow-auto max-h-64">{e.log || "No log yet"}</pre>
                  </td>
                </tr>
              )}
            </Fragment>
          ))}
        </tbody>
      </table>
    </div>
  );
}
