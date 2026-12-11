# AI Citation Bias Analyzer

When an AI assistant answers a news question, which sources does it lean on? This project scores the political lean of the outlets each AI platform cites and compares the platforms side by side, using simulated citation data.

**Live case study:** https://jayd409.github.io/projects/ai-citation-bias-analyzer/

## Business question
When AI assistants cite news sources, how do the political lean and credibility of those sources differ by platform and topic?

## Approach
- Assigns each news outlet a political-lean score (-1 left to +1 right) and a credibility tier.
- Simulates citations from three AI platforms across seven news topics.
- Compares average lean, credibility mix and source concentration (HHI) by platform and topic.

## Key results
- 5,000 citations across 555 simulated conversations and 3 platforms.
- Average lean by platform: Google Gemini -0.006, Perplexity -0.014, ChatGPT -0.085.
- International (813) and Politics (767) are the most-cited topics.

## Data
Fully simulated. Outlet lean scores are author-assigned inputs, and the simulation applies a per-platform offset (for example, ChatGPT citations are shifted slightly left). The platform differences above therefore reflect those assumptions; the project demonstrates the measurement method, not a finding about real AI products. Simulated with a fixed random seed, so every run produces identical results.

## How to run
Requires Python 3.9 or newer.

```bash
git clone https://github.com/jayd409/ai-citation-bias-analyzer.git
cd ai-citation-bias-analyzer
pip install -r requirements.txt
python main.py
```

Then open `outputs/bias_report.html` in a browser.

## Outputs
- `outputs/bias_report.html`

## Project structure
```
.gitignore
main.py
requirements.txt
src/analysis.py
src/charts.py
src/data.py
src/utils.py
```

## Tech stack
Python, pandas, NumPy, Matplotlib, Seaborn

## Author
Jay Desai · [desai.p.jay@gmail.com](mailto:desai.p.jay@gmail.com) · [Portfolio](https://jayd409.github.io) · [GitHub](https://github.com/jayd409)
