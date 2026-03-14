import { FormEvent, useState } from "react";

import { AIInsightsPanel } from "../components/AIInsightsPanel";
import { useAuth } from "../context/AuthContext";
import { generateEmail } from "../services/apiClient";

export function EmailGeneratorPage() {
  const { token } = useAuth();
  const [accountId, setAccountId] = useState("001-ACME");
  const [tone, setTone] = useState("professional");
  const [customerEmail, setCustomerEmail] = useState("Hi team, we need a revised quote and delivery timeline.");
  const [generated, setGenerated] = useState("Generated email will appear here.");

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    if (!token) {
      return;
    }

    const response = await generateEmail(token, {
      account_id: accountId,
      customer_email: customerEmail,
      tone,
    });

    setGenerated(`Subject: ${response.subject}\n\n${response.body}`);
  }

  return (
    <div className="grid gap-4 lg:grid-cols-[1.3fr_1fr] page-entrance">
      <form className="glass-panel space-y-3 p-5" onSubmit={onSubmit}>
        <h2 className="text-xl font-semibold text-ink">Email Generator</h2>
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" value={accountId} onChange={(event) => setAccountId(event.target.value)} />
        <input className="w-full rounded-xl border border-slate-200 px-3 py-2" value={tone} onChange={(event) => setTone(event.target.value)} />
        <textarea
          className="min-h-44 w-full rounded-xl border border-slate-200 px-3 py-2"
          value={customerEmail}
          onChange={(event) => setCustomerEmail(event.target.value)}
        />
        <button className="rounded-xl bg-lagoon px-4 py-2 font-semibold text-white" type="submit">
          Generate Email
        </button>
      </form>

      <AIInsightsPanel title="Generated Email" content={generated} />
    </div>
  );
}
