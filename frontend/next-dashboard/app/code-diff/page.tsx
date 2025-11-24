"use client";

import { useState } from "react";

export default function CodeDiffPage() {
  const [oldCode, setOldCode] = useState("");
  const [newCode, setNewCode] = useState("");
  const [result, setResult] = useState<any>(null);

  const analyzeDiff = async () => {
    const res = await fetch("http://backend:8000/analysis/change", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ old_code: oldCode, new_code: newCode }),
    });

    const data = await res.json();
    setResult(data);
  };

  const renderColoredDiff = (diff: string) => {
    return diff.split("\n").map((line, i) => {
      let color = "text-gray-300";

      if (line.startsWith("+")) color = "text-green-400";
      else if (line.startsWith("-")) color = "text-red-400";
      else if (line.startsWith("@@")) color = "text-purple-400 font-semibold";

      return (
        <div key={i} className={`whitespace-pre-wrap ${color}`}>
          {line}
        </div>
      );
    });
  };

  return (
    <div className="p-8 text-white space-y-8">
      <h1 className="text-3xl font-semibold">Advanced Code Diff Analyzer</h1>
      <p className="text-sm text-gray-400">
        Compare two code versions and get a GitHub-style colored diff, risk level, and changed functions.
      </p>

      {/* Editors */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div>
          <label className="font-medium">Old Code</label>
          <textarea
            className="w-full h-80 bg-black/30 border border-white/20 p-3 rounded-md text-sm font-mono"
            value={oldCode}
            placeholder="Paste old code..."
            onChange={(e) => setOldCode(e.target.value)}
          />
        </div>

        <div>
          <label className="font-medium">New Code</label>
          <textarea
            className="w-full h-80 bg-black/30 border border-white/20 p-3 rounded-md text-sm font-mono"
            value={newCode}
            placeholder="Paste new code..."
            onChange={(e) => setNewCode(e.target.value)}
          />
        </div>
      </div>

      <button
        onClick={analyzeDiff}
        className="px-6 py-3 bg-gradient-to-r from-blue-400 to-purple-500 rounded-md font-semibold"
      >
        Analyze Diff
      </button>

      {/* Output */}
      {result && (
        <div className="mt-10 space-y-6">

          {/* Risk Score */}
          <div className="p-4 bg-black/40 rounded-md border border-white/10">
            <h2 className="text-xl font-semibold mb-2">Risk Score</h2>
            <p className="text-gray-300 text-lg">{result.risk_score}</p>
          </div>

          {/* Changed Functions */}
          <div className="p-4 bg-black/40 rounded-md border border-white/10">
            <h2 className="text-xl font-semibold mb-2">Changed Functions</h2>
            <pre className="text-gray-300 whitespace-pre-wrap">
              {JSON.stringify(result.changed_functions, null, 2)}
            </pre>
          </div>

          {/* Diff Viewer */}
          <div className="p-4 bg-black/40 rounded-md border border-white/10 overflow-auto">
            <h2 className="text-xl font-semibold mb-4">Unified Diff</h2>
            <div className="font-mono text-sm">
              {renderColoredDiff(result.diff)}
            </div>
          </div>

        </div>
      )}
    </div>
  );
}
