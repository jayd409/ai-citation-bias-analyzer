import sys, os
sys.path.insert(0, 'src')
os.makedirs('outputs', exist_ok=True)

from data import make_citations
from analysis import run_analysis
from charts import build_dashboard

df = make_citations(5000)
results = run_analysis(df)

print("AI Citation Bias Analyzer")
print(f"  Conversations : {df['conv_id'].nunique():,}")
print(f"  Total Citations: {len(df):,}")
for platform, bias in results['platform_lean'].items():
    print(f"  {platform} avg lean: {bias:+.3f}")

print("\n--- Citation Bias by Platform ---")
r1 = df.groupby('platform').agg(total_citations=('lean', 'count'), avg_lean=('lean', 'mean')).round(3).sort_values('avg_lean', ascending=False).reset_index()
print(r1.to_string(index=False))

print("\n--- Top Topics by Citation Count ---")
r2 = df.groupby('topic').agg(citations=('lean', 'count'), avg_lean=('lean', 'mean')).round(3).sort_values('citations', ascending=False).head(8).reset_index()
print(r2.to_string(index=False))

build_dashboard(df, results)
print("\nDone — open outputs/bias_report.html")
