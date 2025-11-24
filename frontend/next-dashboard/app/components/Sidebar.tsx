"use client";

type Tab =
  | "repo"
  | "graph"
  | "bugs"
  | "refactor"
  | "traces"
  | "diff";

interface Props {
  active: Tab;
  onChange: (tab: Tab) => void;
}

export function Sidebar({ active, onChange }: Props) {
  const tabs: { id: Tab; label: string }[] = [
    { id: "repo", label: "Repo Overview" },
    { id: "graph", label: "Knowledge Graph" },
    { id: "bugs", label: "Bug Localization" },
    { id: "refactor", label: "Refactor Planner" },
    { id: "diff", label: "Code Diff Analyzer" },
    { id: "traces", label: "Runtime Traces" }
  ];

  return (
    <aside className="sidebar">
      <h1>Code Intel Suite</h1>
      <nav>
        {tabs.map((t) => (
          <button
            key={t.id}
            className={`nav-btn ${active === t.id ? "active" : ""}`}
            onClick={() => onChange(t.id)}
          >
            {t.label}
          </button>
        ))}
      </nav>
    </aside>
  );
}
