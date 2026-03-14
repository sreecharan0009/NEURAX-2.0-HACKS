export function DealHealthScoreCard({ score }: { score: number }) {
  const gradient = score > 75 ? "from-lagoon to-emerald-400" : score > 45 ? "from-amber-500 to-orange-500" : "from-rose-500 to-red-500";

  return (
    <div className="glass-panel p-5">
      <div className="text-sm font-medium text-slate-600">Deal Health Score</div>
      <div className="mt-3 flex items-end justify-between">
        <div className="text-4xl font-bold text-ink">{score.toFixed(1)}</div>
        <div className="text-sm text-slate-500">/100</div>
      </div>
      <div className="mt-4 h-3 overflow-hidden rounded-full bg-slate-200">
        <div className={`h-full rounded-full bg-gradient-to-r ${gradient}`} style={{ width: `${Math.min(100, Math.max(0, score))}%` }} />
      </div>
    </div>
  );
}
