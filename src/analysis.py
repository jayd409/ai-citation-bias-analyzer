import pandas as pd
import numpy as np

def keyword_bias_score(domain: str) -> float:
    """Lexicon approach to estimate political lean from domain name."""
    left_words  = {'progressive','reform','equity','labor','guardian','intercept','nation','slate','vox','atlantic'}
    right_words = {'heritage','daily wire','breitbart','federalist','reason','national review','epoch','patriot','daily caller'}
    d = domain.lower().replace('.com','').replace('.org','').replace('-',' ').replace('the','')
    score = sum(1 for w in right_words if w in d) - sum(1 for w in left_words if w in d)
    return round(max(-1, min(1, score * 0.5)), 2)

def run_analysis(df):
    """Compute citation bias metrics"""
    results = {}

    # Lean distribution by platform
    lean_dist = {}
    for platform in df['platform'].unique():
        p_df = df[df['platform'] == platform]
        left = (p_df['lean'] < -0.3).sum() / len(p_df)
        center = ((p_df['lean'] >= -0.3) & (p_df['lean'] <= 0.3)).sum() / len(p_df)
        right = (p_df['lean'] > 0.3).sum() / len(p_df)
        lean_dist[platform] = {'Left': left, 'Center': center, 'Right': right}
    results['lean_distribution'] = lean_dist

    # Platform lean (avg lean score)
    platform_lean = {}
    for platform in df['platform'].unique():
        p_df = df[df['platform'] == platform]
        platform_lean[platform] = p_df['lean'].mean()
    results['platform_lean'] = platform_lean

    # HHI (citation concentration)
    hhi = {}
    for platform in df['platform'].unique():
        p_df = df[df['platform'] == platform]
        domain_shares = p_df['domain'].value_counts() / len(p_df)
        h = (domain_shares ** 2).sum() * 10000
        hhi[platform] = round(h, 0)
    results['hhi'] = hhi

    # Top domains per platform
    top_doms = {}
    for platform in df['platform'].unique():
        p_df = df[df['platform'] == platform]
        top = p_df['domain'].value_counts().head(10).reset_index()
        top.columns = ['domain', 'count']
        top_doms[platform] = top
    results['top_domains'] = top_doms

    # Credibility breakdown by platform
    cred = {}
    for platform in df['platform'].unique():
        p_df = df[df['platform'] == platform]
        cred[platform] = {
            'tier1': (p_df['tier'] == 1).sum() / len(p_df),
            'tier2': (p_df['tier'] == 2).sum() / len(p_df),
            'tier3': (p_df['tier'] == 3).sum() / len(p_df),
            'tier4': (p_df['tier'] == 4).sum() / len(p_df)
        }
    results['credibility_breakdown'] = cred

    # Satisfaction by tier
    sat_tier = df.groupby('tier')['satisfaction'].mean().to_dict()
    results['satisfaction_by_tier'] = sat_tier

    return results
