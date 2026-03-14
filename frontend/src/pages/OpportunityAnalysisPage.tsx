import { FormEvent, useState } from "react";

import { AIInsightsPanel } from "../components/AIInsightsPanel";
import { DealHealthScoreCard } from "../components/DealHealthScoreCard";
import { useAuth } from "../context/AuthContext";
import { analyzeOpportunity } from "../services/apiClient";

export function OpportunityAnalysisPage() {
  const { token } = useAuth();
  const [opportunityId, setOpportunityId] = useState("006-EXAMPLE");
  const [stage, setStage] = useState("Proposal/Price Quote");
  const [amount, setAmount] = useState(120000);
  const [lastInteractionDays, setLastInteractionDays] = useState(8);
  const [engagementScore, setEngagementScore] = useState(72);
  const [competitorPresent, setCompetitorPresent] = useState(true);
  const [score, setScore] = useState(0);
  const [analysis, setAnalysis] = useState("Run analysis to see win probability and risk drivers.");

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (!token) {
      return;
    }

    const response = await analyzeOpportunity(token, {
      opportunity_id: opportunityId,
      stage,
      amount,
      last_interaction_days: lastInteractionDays,
      customer_engagement_score: engagementScore,
      competitor_present: competitorPresent,
    });

    setScore(response.deal_health_score);
    setAnalysis(
      `${response.summary}\n\nWin Probability: ${(response.win_probability * 100).toFixed(1)}%\nRisk Factors: ${
        response.risk_factors.join(", ") || "None"
      }`
    );
  }

  return (
    <div className="grid gap-4 lg:grid-cols-[1.4fr_1fr] page-entrance">
      <form className="glass-panel space-y-3 p-5" onSubmit={onSubmit}>
        <h2 className="text-xl font-semibold text-ink">Opportunity Analysis</h2>
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" value={opportunityId} onChange={(event) => setOpportunityId(event.target.value)} />
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" value={stage} onChange={(event) => setStage(event.target.value)} />
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" type="number" value={amount} onChange={(event) => setAmount(Number(event.target.value))} />
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" type="number" value={lastInteractionDays} onChange={(event) => setLastInteractionDays(Number(event.target.value))} />
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" type="number" value={engagementScore} onChange={(event) => setEngagementScore(Number(event.target.value))} />
        <label className="flex items-center gap-2 text-sm text-slate-600">
          <input type="checkbox" checked={competitorPresent} onChange={(event) => setCompetitorPresent(event.target.checked)} />
          Competitor present
        </label>
        <button className="rounded-xl bg-lagoon px-4 py-2 font-semibold text-white" type="submit">
          Analyze Opportunity
        </button>
      </form>

      <div className="space-y-4">
        <DealHealthScoreCard score={score} />
        <AIInsightsPanel title="Opportunity Intelligence" content={analysis} />
      </div>
    </div>
  );
}
