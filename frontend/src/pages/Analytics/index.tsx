import { useAsync } from "../../hooks/useAsync";
import { api } from "../../services/api";

export default function Analytics() {
  const { data, error } = useAsync(api.summary, 10000);
  if (error) return <p className="text-red-600">{error}</p>;
  if (!data) return <p>Loading…</p>;
  const max = Math.max(1, ...data.recent_trend.map((d) => d.passed + d.failed));
  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-bold">Analytics</h2>
      <div className="bg-white rounded-xl shadow p-5">
        <h3 className="font-semibold mb-3">Pass / fail by day</h3>
        <div className="flex items-end gap-2 h-40">
          {data.recent_trend.map((d) => (
            <div key={d.date} className="flex-1 flex flex-col justify-end" title={d.date}>
              <div className="bg-red-400" style={{ height: `${(d.failed / max) * 100}%` }} />
              <div className="bg-green-500" style={{ height: `${(d.passed / max) * 100}%` }} />
            </div>
          ))}
          {data.recent_trend.length === 0 && <p className="text-slate-500">No runs yet.</p>}
        </div>
      </div>
      <div className="bg-white rounded-xl shadow p-5">
        <h3 className="font-semibold">Flaky tests</h3>
        <p className="text-sm text-slate-600">
          {data.flaky_tests.length ? data.flaky_tests.map((id) => `#${id}`).join(", ") : "None detected"}
        </p>
      </div>
    </div>
  );
}
