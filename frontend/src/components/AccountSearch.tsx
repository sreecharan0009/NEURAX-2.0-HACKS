export function AccountSearch({
  value,
  onChange,
  onSearch,
  loading,
}: {
  value: string;
  onChange: (value: string) => void;
  onSearch: () => void;
  loading: boolean;
}) {
  return (
    <div className="glass-panel flex flex-col gap-3 p-4 sm:flex-row">
      <input
        className="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm focus:border-lagoon focus:outline-none"
        placeholder="Salesforce Account ID"
        value={value}
        onChange={(event) => onChange(event.target.value)}
      />
      <button
        className="rounded-xl bg-lagoon px-4 py-2 text-sm font-semibold text-white transition hover:bg-teal-700 disabled:cursor-not-allowed disabled:opacity-60"
        type="button"
        onClick={onSearch}
        disabled={loading || !value.trim()}
      >
        {loading ? "Analyzing..." : "Analyze Account"}
      </button>
    </div>
  );
}
