"use client";

import { useState } from "react";
import axios from "axios";
import { API_BASE } from "../lib/api";

export function BugPanel() {
  const [trace, setTrace] = useState<string>("");
  const [results, setResults] = useState<any[] | null>(null);
  const [loading, setLoading] = useState(false);

  const localize = async () => {
    try {
      setLoading(true);
      setResults(null);
      const res = await axios.post(`${API_BASE}/analysis/bug_localize`, {
        stack_trace: trace,
        repo_path: "/app/sample_app"
      });
      setResults(res.data);
    } catch (err) {
      console.error(err);
      alert("Bug localization failed.");
    } finally {
      setLoading(false);
    }
  };

  const exampleTrace = `Traceback (most recent call last):
  File "/app/app/sample_app/api.py", line 4, in handle_order_event
    order_service.process_order(user_id, items)
  File "/app/app/sample_app/services.py", line 6, in process_order
    legacy_flow.sync_legacy_system(user_id, total)
  File "/app/app/sample_app/legacy_flow.py", line 5, in sync_legacy_system
    legacy_gateway.send(payload)
  File "/app/app/sample_app/legacy_gateway.py", line 4, in send
    raise ValueError("Missing user")
ValueError: Missing user`;

  return (
    <section className="panel">
      <h2>Bug Localization</h2>
      <p>Paste a Python traceback to locate probable buggy functions.</p>
      <button
        className="primary"
        style={{ marginBottom: "0.5rem" }}
        onClick={() => setTrace(exampleTrace)}
      >
        Paste Example Traceback
      </button>
      <textarea
        rows={7}
        value={trace}
        onChange={(e) => setTrace(e.target.value)}
        style={{ width: "100%" }}
      />
      <div style={{ marginTop: "0.6rem" }}>
        <button className="primary" onClick={localize} disabled={loading}>
          {loading ? "Analyzing..." : "Find Bug"}
        </button>
      </div>
      {results && (
        <pre style={{ marginTop: "0.7rem" }}>
{JSON.stringify(results, null, 2)}
        </pre>
      )}
    </section>
  );
}
