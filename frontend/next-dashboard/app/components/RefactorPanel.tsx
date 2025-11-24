"use client";

import { useState } from "react";
import axios from "axios";
import { API_BASE } from "../lib/api";

export function RefactorPanel() {
  const [path, setPath] = useState("/app/sample_app");
  const [plan, setPlan] = useState<any | null>(null);
  const [loading, setLoading] = useState(false);

  const buildPlan = async () => {
    try {
      setLoading(true);
      setPlan(null);
      const res = await axios.post(`${API_BASE}/refactor/plan`, {
        repo_path: path,
        dry_run: true
      });
      setPlan(res.data);
    } catch (err) {
      console.error(err);
      alert("Failed to build refactor plan.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="panel">
      <h2>Refactor Planner</h2>
      <p>Detects long, complex, and legacy functions, then suggests a refactor branch.</p>
      <div style={{ display: "flex", gap: "0.6rem", marginTop: "0.6rem" }}>
        <input value={path} onChange={(e) => setPath(e.target.value)} style={{ flex: 1 }} />
        <button className="primary" onClick={buildPlan} disabled={loading}>
          {loading ? "Planning..." : "Plan Refactor"}
        </button>
      </div>
      {plan && (
        <pre style={{ marginTop: "0.7rem" }}>
{JSON.stringify(plan, null, 2)}
        </pre>
      )}
    </section>
  );
}
