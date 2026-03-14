import { useEffect, useState } from "react";

import { useAuth } from "../context/AuthContext";
import { getAccounts } from "../services/apiClient";

export function DashboardPage() {
  const { token } = useAuth();
  const [accountCount, setAccountCount] = useState(0);

  useEffect(() => {
    async function load() {
      if (!token) {
        return;
      }
      const accounts = await getAccounts(token);
      setAccountCount(accounts.length);
    }

    void load();
  }, [token]);

  return (
    <div className="grid gap-4 sm:grid-cols-3">
      <section className="glass-panel page-entrance p-5">
        <p className="text-sm text-slate-500">Tracked Accounts</p>
        <p className="mt-2 text-3xl font-bold text-ink">{accountCount}</p>
      </section>
      <section className="glass-panel page-entrance p-5" style={{ animationDelay: "80ms" }}>
        <p className="text-sm text-slate-500">Automations</p>
        <p className="mt-2 text-3xl font-bold text-lagoon">n8n Connected</p>
      </section>
      <section className="glass-panel page-entrance p-5" style={{ animationDelay: "160ms" }}>
        <p className="text-sm text-slate-500">AI Agent Mesh</p>
        <p className="mt-2 text-3xl font-bold text-ember">5 Agents Online</p>
      </section>
    </div>
  );
}
