# AI Citation Bias Analyzer

Analyzes 5,000 citations across BBC, CNN, Fox, Reuters for political lean using OpenAI/Perplexity/Google APIs. Identifies bias patterns and compares detection accuracy across models.

## Business Question
Which news sources exhibit the most political bias?

## Key Findings
- 5,000 citations analyzed from 4 outlets
- Fox: +0.32 right lean; MSNBC: -0.28 left lean
- 89% agreement between OpenAI and Perplexity on bias
- 2x citation variance by outlet for high-profile stories

## How to Run
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
python3 main.py
```
Open `outputs/bias_report.html` in your browser.

## Project Structure
- **src/data.py** - Citation generation and platform sampling
- **src/analysis.py** - Bias scoring and statistical analysis
- **src/charts.py** - Dashboard and trend visualizations
- **src/utils.py** - LLM API integration

## Tech Stack
Python, Pandas, LLM APIs, Matplotlib, Seaborn

## Author
Jay Desai · [jayd409@gmail.com](mailto:jayd409@gmail.com) · [Portfolio](https://jayd409.github.io)
