export function metricLabel(key: string): string {
  const labels: Record<string, string> = {
    best_mAP50: "mAP50",
    best_mAP50_95: "mAP50-95",
    "best_mAP50-95": "mAP50-95",
    best_precision: "Precision",
    best_recall: "Recall",
    last_epoch: "Last epoch",
    "metrics/mAP50(B)": "mAP50",
    "metrics/mAP50-95(B)": "mAP50-95",
    "metrics/precision(B)": "Precision",
    "metrics/recall(B)": "Recall",
  };
  return labels[key] ?? key.replace(/^metrics\//u, "").replace(/\(B\)$/u, "");
}


export function formatMetricValue(value: number): string {
  if (Math.abs(value) < 1 && value !== 0) return value.toFixed(4);
  if (Math.abs(value) < 100) return value.toFixed(3).replace(/\.?0+$/u, "");
  return value.toLocaleString("ko-KR", { maximumFractionDigits: 2 });
}
