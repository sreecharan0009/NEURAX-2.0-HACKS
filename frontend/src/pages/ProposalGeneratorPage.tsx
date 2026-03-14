import { FormEvent, useState } from "react";

import { AIInsightsPanel } from "../components/AIInsightsPanel";
import { useAuth } from "../context/AuthContext";
import { generateProposal } from "../services/apiClient";

export function ProposalGeneratorPage() {
  const { token } = useAuth();
  const [form, setForm] = useState({
    account_id: "001-ACME",
    opportunity_id: "006-EXAMPLE",
    client_overview: "Acme Corp is modernizing a distributed sales operation.",
    problem_statement: "Current lead follow-up cycles are inconsistent and slow.",
    proposed_solution: "Deploy AI sales assistants with workflow automation and predictive scoring.",
    pricing: "$42,000 annually",
    timeline: "8 weeks implementation",
  });
  const [proposal, setProposal] = useState("Generated proposal will appear here.");

  function update<K extends keyof typeof form>(key: K, value: string) {
    setForm((current) => ({ ...current, [key]: value }));
  }

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (!token) {
      return;
    }

    const response = await generateProposal(token, form);
    setProposal(response.proposal_markdown);
  }

  return (
    <div className="grid gap-4 lg:grid-cols-[1.3fr_1fr] page-entrance">
      <form className="glass-panel grid gap-3 p-5" onSubmit={onSubmit}>
        <h2 className="text-xl font-semibold text-ink">Proposal Generator</h2>
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" value={form.account_id} onChange={(event) => update("account_id", event.target.value)} />
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" value={form.opportunity_id} onChange={(event) => update("opportunity_id", event.target.value)} />
        <textarea className="min-h-24 w-full rounded-xl border border-slate-200 px-3 py-2" value={form.client_overview} onChange={(event) => update("client_overview", event.target.value)} />
        <textarea className="min-h-24 w-full rounded-xl border border-slate-200 px-3 py-2" value={form.problem_statement} onChange={(event) => update("problem_statement", event.target.value)} />
        <textarea className="min-h-24 w-full rounded-xl border border-slate-200 px-3 py-2" value={form.proposed_solution} onChange={(event) => update("proposed_solution", event.target.value)} />
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" value={form.pricing} onChange={(event) => update("pricing", event.target.value)} />
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" value={form.timeline} onChange={(event) => update("timeline", event.target.value)} />
        <button className="rounded-xl bg-ink px-4 py-2 font-semibold text-white" type="submit">
          Generate Proposal
        </button>
      </form>

      <AIInsightsPanel title="Proposal Draft" content={proposal} />
    </div>
  );
}
