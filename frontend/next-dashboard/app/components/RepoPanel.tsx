"use client";

import { useState } from "react";
import axios from "axios";
import { API_BASE } from "../lib/api";

export function RepoPanel() {
  const [path, setPath] = useState("/app/sample_app");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any | null>(null);

  const analyze = async () => {
    try {
      setLoading(true);
      setResult(null);
      const res = await axios.post(`${API_BASE}/analysis/analyze`, { path });
      setResult(res.data);
    } catch (err: any) {
      console.error(err?.response?.data || err);
      alert("Failed to analyze repository. Check backend and path.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="panel">
      <h2>Repository Analysis</h2>
      <p>Point the engine at a Python codebase to build stats and a call graph.</p>
      <div style={{ display: "flex", gap: "0.6rem", marginTop: "0.6rem" }}>
        <input
          value={path}
          onChange={(e) => setPath(e.target.value)}
          placeholder="/absolute/path/to/python/repo"
          style={{ flex: 1 }}
        />
        <button className="primary" onClick={analyze} disabled={loading}>
          {loading ? "Analyzing..." : "Analyze"}
        </button>
      </div>
      {result && (
        <pre style={{ marginTop: "0.75rem" }}>
{JSON.stringify(result.repo_summary, null, 2)}
        </pre>
      )}
    </section>
  );
}
