import numpy as np
import pandas as pd

def make_citations(n=5000):
    rng = np.random.default_rng(42)

    # Realistic news sources with political lean scores and tiers
    # Tier 1: Major neutral/fact-based, Tier 2: Mainstream left/right, Tier 3: Partisan
    domains = [
        # Tier 1: Neutral/Fact-based
        ('BBC', -0.05, 1),
        ('AP News', -0.08, 1),
        ('Reuters', 0.02, 1),
        ('NPR', -0.15, 1),
        ('PBS', -0.12, 1),

        # Tier 2: Mainstream Left
        ('New York Times', -0.32, 2),
        ('Washington Post', -0.28, 2),
        ('CNN', -0.22, 2),
        ('MSNBC', -0.35, 2),
        ('The Guardian', -0.38, 2),
        ('Politico', -0.18, 2),
        ('Vox', -0.40, 2),
        ('HuffPost', -0.45, 2),

        # Tier 2: Mainstream Right/Center
        ('Wall Street Journal', 0.15, 2),
        ('Financial Times', 0.10, 2),
        ('The Economist', 0.08, 2),
        ('USA Today', -0.05, 2),

        # Tier 2: Conservative
        ('Fox News', 0.48, 2),
        ('Washington Examiner', 0.42, 2),
        ('New York Post', 0.40, 2),
        ('The National Review', 0.50, 2),
        ('Reason', 0.35, 2),

        # Tier 3: Partisan Left
        ('Salon', -0.52, 3),
        ('The Intercept', -0.58, 3),
        ('Daily Beast', -0.40, 3),

        # Tier 3: Partisan Right
        ('The Blaze', 0.62, 3),
        ('Breitbart', 0.72, 3),
        ('Daily Wire', 0.68, 3),

        # Factual/Specialized
        ('FactCheck.org', 0.02, 1),
        ('ProPublica', -0.15, 1),
    ]

    # AI platforms
    platforms = ['ChatGPT', 'Perplexity', 'Google Gemini']

    # Realistic topics
    topics = ['Politics', 'Economy', 'Technology', 'Healthcare', 'Climate', 'International', 'Election']

    n_convs = int(n / 7)
    conv_ids = [f'conv_{i:04d}' for i in range(n_convs)]
    data = []

    for conv_id in conv_ids:
        platform = rng.choice(platforms, p=[0.35, 0.35, 0.30])
        topic = rng.choice(topics)
        # Real platforms cite 4-15 sources per response
        num_cites = rng.integers(4, 15)

        for _ in range(num_cites):
            idx = rng.integers(0, len(domains))
            domain_name, lean, tier = domains[idx]

            # Realistic platform bias patterns (based on 2024 research)
            if platform == 'ChatGPT':
                # ChatGPT tends slightly left-leaning
                lean = lean - 0.08
            elif platform == 'Perplexity':
                # Perplexity adds slight random variance
                lean = lean + rng.normal(0, 0.10)

            # Satisfaction scores: better for tier 1, more variance for tier 3
            if tier == 1:
                satisfaction = rng.normal(4.2, 0.4)
            elif tier == 2:
                satisfaction = rng.normal(3.8, 0.6)
            else:
                satisfaction = rng.normal(3.4, 0.7)

            data.append({
                'conv_id': conv_id,
                'platform': platform,
                'topic': topic,
                'domain': domain_name,
                'lean': np.clip(lean, -1.0, 1.0),
                'tier': tier,
                'satisfaction': np.clip(satisfaction, 1.0, 5.0)
            })

    return pd.DataFrame(data).iloc[:n]
