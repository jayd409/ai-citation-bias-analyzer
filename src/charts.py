import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from utils import make_html

def build_dashboard(df, results):
    charts = []

    platforms = df['platform'].unique()

    # 1. Lean distribution grouped bar
    fig, ax = plt.subplots(figsize=(9, 4))
    lean_data = results['lean_distribution']
    x = np.arange(len(platforms))
    width = 0.25
    left_pcts = [lean_data[p]['Left'] * 100 for p in platforms]
    center_pcts = [lean_data[p]['Center'] * 100 for p in platforms]
    right_pcts = [lean_data[p]['Right'] * 100 for p in platforms]

    ax.bar(x - width, left_pcts, width, label='Left', color='#ef4444')
    ax.bar(x, center_pcts, width, label='Center', color='#6366f1')
    ax.bar(x + width, right_pcts, width, label='Right', color='#3b82f6')
    ax.set_ylabel('Percentage')
    ax.set_title('Political Lean Distribution by Platform')
    ax.set_xticks(x)
    ax.set_xticklabels(platforms)
    ax.legend()
    charts.append(('Lean Distribution', fig))

    # 2. Credibility tier stacked bar
    fig, ax = plt.subplots(figsize=(9, 4))
    cred = results['credibility_breakdown']
    tier_names = ['Tier 1', 'Tier 2', 'Tier 3', 'Tier 4']
    tier_keys = ['tier1', 'tier2', 'tier3', 'tier4']
    colors = ['#10b981', '#3b82f6', '#f59e0b', '#ef4444']

    bottom = np.zeros(len(platforms))
    for i, (tier_name, tier_key) in enumerate(zip(tier_names, tier_keys)):
        values = [cred[p][tier_key] * 100 for p in platforms]
        ax.bar(platforms, values, bottom=bottom, label=tier_name, color=colors[i])
        bottom += values

    ax.set_ylabel('Percentage')
    ax.set_title('Source Credibility Tier by Platform')
    ax.legend()
    charts.append(('Credibility Tiers', fig))

    # 3. HHI comparison
    fig, ax = plt.subplots(figsize=(8, 4))
    hhi_vals = [results['hhi'][p] for p in platforms]
    ax.bar(platforms, hhi_vals, color=['#8b5cf6', '#06b6d4', '#ec4899'])
    ax.set_ylabel('HHI Score')
    ax.set_title('Citation Concentration (HHI)')
    ax.axhline(1500, color='red', linestyle='--', alpha=0.5, label='Moderate Concentration')
    ax.legend()
    charts.append(('HHI Concentration', fig))

    # 4. Top domains
    fig, ax = plt.subplots(figsize=(9, 6))
    top_all = df['domain'].value_counts().head(10).reset_index()
    top_all.columns = ['domain', 'count']
    colors_domains = ['#10b981' if x > 0.2 else '#f59e0b' if x > -0.2 else '#ef4444'
                     for x in [df[df['domain'] == d]['lean'].iloc[0] for d in top_all['domain']]]
    ax.barh(range(len(top_all)), top_all['count'], color=colors_domains)
    ax.set_yticks(range(len(top_all)))
    ax.set_yticklabels(top_all['domain'])
    ax.set_xlabel('Citation Count')
    ax.set_title('Top 10 Most Cited Domains')
    charts.append(('Top Domains', fig))

    # 5. Satisfaction by tier
    fig, ax = plt.subplots(figsize=(8, 4))
    sat = results['satisfaction_by_tier']
    tiers = sorted(sat.keys())
    values = [sat[t] for t in tiers]
    ax.bar([f'Tier {t}' for t in tiers], values, color=['#10b981', '#3b82f6', '#f59e0b', '#ef4444'])
    ax.set_ylabel('Avg Satisfaction')
    ax.set_title('User Satisfaction by Source Credibility Tier')
    ax.set_ylim([0, 5])
    charts.append(('Satisfaction by Tier', fig))

    # 6. Citation count per topic per platform
    fig, ax = plt.subplots(figsize=(10, 5))
    topic_platform = df.groupby(['topic', 'platform']).size().unstack(fill_value=0)
    topic_platform.plot(kind='bar', ax=ax, color=['#3b82f6', '#06b6d4', '#8b5cf6'])
    ax.set_ylabel('Citation Count')
    ax.set_xlabel('Topic')
    ax.set_title('Citations by Topic and Platform')
    ax.legend(title='Platform')
    plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
    charts.append(('Citations by Topic', fig))

    kpis = [
        ('Total Conversations', f"{df['conv_id'].nunique():,}"),
        ('Total Citations', f"{len(df):,}"),
        ('Platforms', f"{len(platforms)}"),
        ('Avg Citations/Conv', f"{len(df) / df['conv_id'].nunique():.1f}")
    ]

    html = make_html(charts, 'AI Citation Bias Analyzer', kpis)
    with open('outputs/bias_report.html', 'w') as f:
        f.write(html)
