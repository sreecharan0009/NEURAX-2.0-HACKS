import { useEffect, useState } from "react";

import { AccountSearch } from "../components/AccountSearch";
import { AIInsightsPanel } from "../components/AIInsightsPanel";
import { useAuth } from "../context/AuthContext";
import { analyzeAccount, getAccounts } from "../services/apiClient";
import type { AccountResponse } from "../types/api";

export function AccountInsightsPage() {
  const { token } = useAuth();
  const [accounts, setAccounts] = useState<AccountResponse[]>([]);
  const [accountId, setAccountId] = useState("");
  const [insight, setInsight] = useState("Pick an account and generate AI intelligence.");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    async function load() {
      if (!token) {
        return;
      }
      const data = await getAccounts(token);
      setAccounts(data);
      if (data.length > 0) {
        setAccountId(data[0].salesforce_id);
      }
    }

    void load();
  }, [token]);

  async function handleAnalyze() {
    if (!token || !accountId) {
      return;
    }
    setLoading(true);
    try {
      const response = await analyzeAccount(token, accountId);
      setInsight(response.insight);
    } catch (error) {
      setInsight(error instanceof Error ? error.message : "Unable to analyze account");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-4 page-entrance">
      <AccountSearch value={accountId} onChange={setAccountId} onSearch={handleAnalyze} loading={loading} />

      <div className="glass-panel p-4">
        <p className="text-sm font-medium text-slate-600">Accounts</p>
        <div className="mt-3 grid gap-2 sm:grid-cols-2 lg:grid-cols-3">
          {accounts.map((account) => (
            <button
              key={account.salesforce_id}
              type="button"
              onClick={() => setAccountId(account.salesforce_id)}
              className={`rounded-xl border px-3 py-2 text-left transition ${
                accountId === account.salesforce_id
                  ? "border-lagoon bg-teal-50"
                  : "border-slate-200 bg-white hover:border-slate-300"
              }`}
            >
              <div className="font-semibold text-ink">{account.name}</div>
              <div className="text-xs text-slate-500">{account.salesforce_id}</div>
            </button>
          ))}
        </div>
      </div>

      <AIInsightsPanel title="Account Intelligence" content={insight} />
    </div>
  );
}
