export interface UsageMetrics { documentCount: number; readyDocumentCount: number; queryCount: number; promptTokens: number; completionTokens: number; embeddingTokens: number; costEstimateUsd: number; }

export function UsageSummary({ metrics }: { metrics: UsageMetrics }): JSX.Element {
  const items = [
    ["Ready documents", `${metrics.readyDocumentCount} / ${metrics.documentCount}`],
    ["Grounded questions", String(metrics.queryCount)],
    ["Prompt words", String(metrics.promptTokens)],
    ["Answer words", String(metrics.completionTokens)],
    ["Indexed words", String(metrics.embeddingTokens)],
    ["Estimated cost", `$${metrics.costEstimateUsd.toFixed(2)}`],
  ];
  return <section className="usagePanel" aria-labelledby="usage-heading"><p className="eyebrow">Workspace activity</p><h1 id="usage-heading">Usage, kept legible.</h1><p className="muted">Metrics are calculated from the documents and grounded questions in this workspace.</p><dl className="usageGrid">{items.map(([label, value]) => <div key={label}><dt>{label}</dt><dd>{value}</dd></div>)}</dl></section>;
}
