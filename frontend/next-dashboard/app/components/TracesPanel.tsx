"use client";

import { useState } from "react";
import axios from "axios";
import { API_BASE } from "../lib/api";

export function TracesPanel() {
  const [traces, setTraces] = useState<any[] | null>(null);
  const [loading, setLoading] = useState(false);

  const loadTraces = async () => {
    try {
      setLoading(true);
      setTraces(null);
      const res = await axios.get(`${API_BASE}/tracing/recent`);
      setTraces(res.data.traces);
    } catch (err) {
      console.error(err);
      alert("Failed to load traces.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="panel">
      <h2>Runtime Traces</h2>
      <p>Simple OpenTelemetry-style spans from the analysis pipeline.</p>
      <button className="primary" onClick={loadTraces} disabled={loading}>
        {loading ? "Loading..." : "Load Traces"}
      </button>
      {traces && (
        <pre style={{ marginTop: "0.7rem" }}>
{JSON.stringify(traces, null, 2)}
        </pre>
      )}
    </section>
  );
}
