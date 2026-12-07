import { useState } from "react";
import { useAsync } from "../../hooks/useAsync";
import { api, getToken } from "../../services/api";

export default function Reports() {
  const { data } = useAsync(api.listExecutions);
  const [msg, setMsg] = useState("");

  const generate = async (id: number, format: "pdf" | "allure") => {
    try {
      const r = await api.generateReport(id, format);
      if (format === "pdf") {
        // Authenticated download: fetch as blob, then open.
        const res = await fetch(r.download_url!, { headers: { Authorization: `Bearer ${getToken()}` } });
        window.open(URL.createObjectURL(await res.blob()), "_blank");
      }
      setMsg(`Report generated for execution #${id}`);
    } catch (e) {
      setMsg((e as Error).message);
    }
  };

  return (
    <div className="space-y-4">
      <h2 className="text-2xl font-bold">Reports</h2>
      {msg && <p className="text-sm text-slate-600">{msg}</p>}
      <ul className="bg-white rounded-xl shadow divide-y">
        {data?.map((e) => (
          <li key={e.id} className="p-3 flex justify-between items-center text-sm">
            <span>Execution #{e.id} — {e.status}</span>
            <span className="space-x-2">
              <button className="text-blue-600" onClick={() => generate(e.id, "pdf")}>PDF</button>
              <button className="text-blue-600" onClick={() => generate(e.id, "allure")}>Allure</button>
            </span>
          </li>
        ))}
      </ul>
    </div>
  );
}
