# The Future of AI in the Job Market
### CP468 · Artificial Intelligence — Bonus Presentation
**Wilfrid Laurier University**

---

## Thesis

> **AI is not eliminating careers — it is eliminating entry points.**

The traditional career ladder is breaking at the bottom rung. Companies are optimizing rationally (per the CP468 rational agent framework) but incorrectly — removing the pipeline that generates their own future senior talent. Remote work compounded this by cutting off the informal learning that early-career roles depended on. The result is a structural *transition gap* between the skills universities teach and the skills employers now expect on day one.

---

## Repository Contents

```
/
├── README.md                   ← You are here
├── slides/
│   └── CP468_AI_JobMarket_Presentation.pptx
├── data/
│   ├── key_statistics.csv          ← All cited stats in one place
│   ├── youth_unemployment_ca.csv   ← Canadian youth vs adult unemployment
│   ├── entry_level_jobs_index.csv  ← Indexed job posting decline (tech + finance)
│   └── growing_roles.csv           ← Roles growing YoY with % estimates
├── charts/
│   ├── youth_unemployment.png      ← Chart: CA youth vs adult unemployment
│   ├── entry_level_decline.png     ← Chart: Tech + finance entry role decline
│   ├── growing_roles.png           ← Chart: Fastest-growing AI-adjacent roles
│   └── transition_gap.png          ← Diagram: The transition gap
└── generate_charts.py              ← Python script to regenerate all charts
```

---

## Key Arguments

### 1. AI is eliminating entry points, not entire careers
Modern LLMs automate the cognitive workflows that used to justify junior hiring — data pulls, first-draft reports, model templates, boilerplate code. Senior roles remain; the bottom rungs are gone.

### 2. The career ladder is breaking at the bottom
Companies using the rational agent framework from our course: their performance measure is output per cost unit, and AI is the optimal action. But removing junior roles destroys the talent pipeline that generates future seniors. Rational short-term, miscalculated long-term.

### 3. The transition gap is real
Schools teach foundational knowledge. Employers now expect AI-augmented judgment on day one. Entry roles used to bridge that gap. Without them, qualified graduates are structurally trapped.

---

## Data Sources

| Statistic | Value | Source |
|-----------|-------|--------|
| Canadian youth unemployment (2024) | 17.6% | Statistics Canada, Table 14-10-0287-01 |
| Entry-level tech job postings decline | −40% (2022–2024) | LinkedIn Economic Graph |
| New grads unable to find matching roles | 62% | RBC Future of Work, 2024 |
| Junior finance role decline | ~30–40% (2021–2024) | Goldman Sachs; Wall Street Oasis |
| Mentorship time reduction (remote) | −25% | Stanford/NBER, Bloom et al. 2022 |
| AI investment in finance | $8B+ (2023) | McKinsey Global Institute |

---

## CP468 Course Connections

This presentation deliberately connects to concepts from the course:

| Concept | Slide | Application |
|---------|-------|-------------|
| Rational agent framework (Russell & Norvig) | 4 | Firms as rational agents optimizing per cost |
| Rule-based vs. learning systems | 11 | Why LLMs are a qualitatively bigger threat than prior automation |
| Learning agent architecture | 11 | Cutting junior roles breaks the human learning feedback loop |
| PEAS framework | 11 | Predicts firm behavior from performance measure alone |
| Generalization vs. memorization | 11 | Why human judgment still matters — and how it's built |

---

## Full Citation List

1. Statistics Canada (2024). *Labour Force Survey: Youth Unemployment Rate (Ages 15–24)*. Table 14-10-0287-01. https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1410028701
2. LinkedIn Economic Graph (2024). *Entry-Level Hiring Trends Report*. https://economicgraph.linkedin.com
3. RBC Future Skills Centre (2024). *Bridging the Skills Gap: AI and the Canadian Labour Market*. https://rbcfutureskills.ca
4. Goldman Sachs Global Investment Research (2023). *The Potentially Large Effects of Artificial Intelligence on Economic Growth*. https://www.goldmansachs.com/intelligence/pages/generative-ai-could-raise-global-gdp-by-7-percent.html
5. McKinsey Global Institute (2023). *The Economic Potential of Generative AI*. https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-economic-potential-of-generative-ai
6. World Economic Forum (2025). *Future of Jobs Report 2025*. https://www.weforum.org/reports/the-future-of-jobs-report-2025
7. Bloom, N., Han, R., & Liang, J. (2022). *How Hybrid Working From Home Works Out*. NBER Working Paper 28731. https://www.nber.org/papers/w28731
8. Microsoft (2023). *Work Trend Index: Will AI Fix Work?* https://www.microsoft.com/en-us/worklab/work-trend-index
9. Indeed Hiring Lab (2024). *The Shifting Landscape of Entry-Level Job Requirements*. https://www.hiringlab.org
10. Russell, S. & Norvig, P. (2010). *Artificial Intelligence: A Modern Approach* (3rd ed.). Prentice Hall.
11. Weng, L. (2023). *LLM-Powered Autonomous Agents*. https://lilianweng.github.io/posts/2023-06-23-agent/
12. Wall Street Oasis (2024). *Investment Banking Analyst Compensation & Class Size Survey*. https://www.wallstreetoasis.com
13. Bank of Canada (2024). *Assessing the Impact of AI Automation on Labour Markets*. https://www.bankofcanada.ca

---

## Further Reading

See [`RESOURCES.md`](RESOURCES.md) for a curated list of articles, papers, tools, and datasets organized by topic.

---

*Presented in partial fulfillment of CP468 bonus mark requirements. All data cited; charts generated from `generate_charts.py`.*
