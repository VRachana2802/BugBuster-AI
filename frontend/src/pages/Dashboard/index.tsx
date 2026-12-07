import { useAsync } from "../../hooks/useAsync";
import { api } from "../../services/api";

function Card({ label, value }: { label: string; value: string | number }) {
  return (
    <div className="bg-white rounded-xl shadow p-5">
      <div className="text-sm text-slate-500">{label}</div>
      <div className="text-3xl font-semibold mt-1">{value}</div>
    </div>
  );
}

export default function Dashboard() {
  const { data, error, loading } = useAsync(api.summary, 5000);
  if (loading) return <p>Loading…</p>;
  if (error || !data) return <p className="text-red-600">{error}</p>;
  return (
    <div className="space-y-6">
      <h2 className="text-2xl font-bold">Dashboard</h2>
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <Card label="Test cases" value={data.total_tests} />
        <Card label="Executions" value={data.total_executions} />
        <Card label="Pass rate" value={`${data.pass_rate}%`} />
        <Card label="Avg duration" value={`${data.avg_duration_seconds}s`} />
      </div>
    </div>
  );
}
