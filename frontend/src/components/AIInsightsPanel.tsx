export function AIInsightsPanel({ title, content }: { title: string; content: string }) {
  return (
    <div className="glass-panel p-5 page-entrance">
      <h3 className="text-lg font-semibold text-ink">{title}</h3>
      <p className="mt-3 whitespace-pre-wrap text-sm leading-6 text-slate-700">{content}</p>
    </div>
  );
}
