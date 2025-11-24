"use client";

import React, { useState } from "react";
import { Sidebar } from "./components/Sidebar";
import { RepoPanel } from "./components/RepoPanel";
import { GraphPanel } from "./components/GraphPanel";
import { BugPanel } from "./components/BugPanel";
import { RefactorPanel } from "./components/RefactorPanel";
import { TracesPanel } from "./components/TracesPanel";
import CodeDiffPage from "./code-diff/page";  // <-- add this import

type Tab = "repo" | "graph" | "bugs" | "refactor" | "traces" | "diff";
// ↑ must include "diff"

export default function Page() {
  const [tab, setTab] = useState<Tab>("repo");

  return (
    <div className="dashboard">
      {/* FIX: wrap setTab so it matches Sidebar type */}
      <Sidebar active={tab} onChange={(t: Tab) => setTab(t)} />

      <main className="main">
        {tab === "repo" && <RepoPanel />}
        {tab === "graph" && <GraphPanel />}
        {tab === "bugs" && <BugPanel />}
        {tab === "refactor" && <RefactorPanel />}
        {tab === "traces" && <TracesPanel />}
        {tab === "diff" && <CodeDiffPage />}  {/* <-- added this */}
      </main>
    </div>
  );
}
