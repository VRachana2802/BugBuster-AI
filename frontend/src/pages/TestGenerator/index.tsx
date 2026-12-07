import { FormEvent, useState } from "react";
import { api } from "../../services/api";
import type { TestCase } from "../../types";

export default function TestGenerator() {
  const [requirement, setRequirement] = useState("");
  const [url, setUrl] = useState("");
  const [kind, setKind] = useState<"ui" | "api">("ui");
  const [result, setResult] = useState<TestCase | null>(null);
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState("");

  const generate = async (e: FormEvent) => {
    e.preventDefault();
    setBusy(true);
    setMsg("");
    try {
      setResult(await api.generateTest(requirement, url, kind));
    } catch (err) {
      setMsg((err as Error).message);
    } finally {
      setBusy(false);
    }
  };

  const run = async () => {
    if (!result) return;
    const ex = await api.runTest(result.id);
    setMsg(`Execution #${ex.id} queued — see the Executions page.`);
  };

  return (
    <div className="max-w-3xl space-y-4">
      <h2 className="text-2xl font-bold">AI Test Generator</h2>
      <form onSubmit={generate} className="space-y-3">
        <textarea className="w-full border rounded p-3 h-28" required minLength={5}
                  placeholder="Describe the behaviour to test in plain English…"
                  value={requirement} onChange={(e) => setRequirement(e.target.value)} />
        <div className="flex gap-3">
          <input className="flex-1 border rounded px-3 py-2" placeholder="Target URL"
                 value={url} onChange={(e) => setUrl(e.target.value)} />
          <select className="border rounded px-3" value={kind} onChange={(e) => setKind(e.target.value as "ui" | "api")}>
            <option value="ui">UI (Selenium)</option>
            <option value="api">API</option>
          </select>
          <button disabled={busy} className="bg-slate-900 text-white rounded px-4">
            {busy ? "Generating…" : "Generate"}
          </button>
        </div>
      </form>
      {msg && <p className="text-sm text-slate-600">{msg}</p>}
      {result && (
        <div className="space-y-2">
          <pre className="bg-slate-900 text-green-300 text-sm p-4 rounded overflow-auto">{result.script}</pre>
          <button onClick={run} className="bg-green-600 text-white rounded px-4 py-2">Run now</button>
        </div>
      )}
    </div>
  );
}
