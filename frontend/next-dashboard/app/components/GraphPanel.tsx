"use client";

import { useState } from "react";
import axios from "axios";
import { API_BASE } from "../lib/api";

interface Node {
  id: string;
  label: string;
  complexity: number;
  legacy_score: number;
}

interface Edge {
  source: string;
  target: string;
}

export function GraphPanel() {
  const [nodes, setNodes] = useState<Node[]>([]);
  const [edges, setEdges] = useState<Edge[]>([]);
  const [loading, setLoading] = useState(false);

  const loadGraph = async () => {
    try {
      setLoading(true);
      const res = await axios.get(`${API_BASE}/graph/overview`, {
        params: { path: "/app/sample_app" }
      });
      setNodes(res.data.nodes);
      setEdges(res.data.edges);
    } catch (err) {
      console.error(err);
      alert("Failed to load graph.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="panel">
      <h2>Knowledge Graph</h2>
      <p>Visualizes functions as nodes and calls as edges (simplified).</p>
      <button className="primary" onClick={loadGraph} disabled={loading}>
        {loading ? "Loading..." : "Load Graph"}
      </button>
      <div style={{ display: "flex", gap: "1rem", marginTop: "0.75rem" }}>
        <div style={{ flex: 1 }}>
          <h3>Nodes</h3>
          <pre>
{JSON.stringify(nodes.slice(0, 20), null, 2)}
          </pre>
        </div>
        <div style={{ flex: 1 }}>
          <h3>Edges</h3>
          <pre>
{JSON.stringify(edges.slice(0, 20), null, 2)}
          </pre>
        </div>
      </div>
    </section>
  );
}
