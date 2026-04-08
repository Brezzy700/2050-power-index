# 🌍 The 2050 Power Index
### Predicting the Next Global Superpowers Using Data Science

> *Journalists guess. Politicians argue. I let the data decide.*

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![World Bank](https://img.shields.io/badge/Data-World%20Bank%20API-brightgreen?style=flat-square)
![Status](https://img.shields.io/badge/Status-Complete-gold?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)

---

## 📌 Project Overview

Most superpower predictions are based on **opinion**. This project builds a data-driven **6-Pillar Power Index** using 25 real-world indicators across 50 countries, sourced live from the World Bank API. Historical data spanning 2000–2023 is used to project each country's trajectory forward to **2050** using linear regression.

The results are surprising. The #1 predicted superpower of 2050 is not who most people expect.

---

## 🔑 Key Findings

| Finding | Detail |
|---|---|
| 🥇 **#1 Superpower 2050** | China (Score: 78.07) — pulling 11 points ahead of the USA |
| 📉 **Biggest Faller** | Canada drops 14 places — the G7 nation nobody warned about |
| 🚀 **Biggest Risers** | Qatar & Saudi Arabia both jump 16 places each |
| 🌏 **Dark Horse** | Vietnam jumps 13 places to #15 — nobody is talking about this |
| 🌸 **Silent Decline** | Japan falls from #11 to #24 by 2050 |
| 🌍 **Africa** | South Africa leads the continent at #35; Nigeria ranks #50 |

---

## 🏗️ The 6-Pillar Framework

| Pillar | Weight | Key Indicators |
|---|---|---|
| 🏦 Economic Power | 25% | GDP per capita, growth rate, trade, FDI, exports |
| 🎓 Human Capital | 20% | Education spend, working-age population, life expectancy |
| 💻 Tech & Innovation | 20% | R&D spend, internet penetration, patents, high-tech exports |
| ⚔️ Military Strength | 15% | Military expenditure (% GDP and total USD) |
| 🌐 Geopolitical Influence | 10% | Export reach, remittances, tourist arrivals |
| 🌱 Climate Resilience | 10% | Renewable energy share, forest cover |

---

## 📁 Repository Structure

```
2050-power-index/
│
├── power_index_data_collector.py   # Phase A: Pulls data from World Bank API
├── power_index_raw.csv             # Raw dataset (50 countries × 24 years × 25 indicators)
├── power_index_2050_rankings.csv   # Final 2050 country rankings
├── power_index_full.csv            # Full dataset with projections (2000–2050)
├── 2050_power_index_report.html    # Interactive report (open in browser)
└── README.md                       # You are here
```

---

## 🚀 How to Reproduce

### 1. Clone the repo
```bash
git clone https://github.com/Brezzy700/2050-power-index.git
cd 2050-power-index
```

### 2. Install dependencies
```bash
pip install requests pandas openpyxl scikit-learn
```

### 3. Run data collection (Phase A)
```bash
python power_index_data_collector.py
```
This pulls live data from the World Bank API. Runtime: ~3–5 minutes.

### 4. View the report
Open `2050_power_index_report.html` in any browser. No server needed.

---

## 📊 Data Sources

| Source | What it provides |
|---|---|
| [World Bank Open Data](https://data.worldbank.org/) | All 25 economic, social, tech & climate indicators |
| [SIPRI](https://www.sipri.org/) | Military expenditure reference |
| [World Bank API](https://datahelpdesk.worldbank.org/knowledgebase/articles/889392) | Live data access — no API key required |

---

## 🛠️ Tools & Technologies

- **Python** — pandas, scikit-learn, requests, numpy
- **World Bank API** — free, no authentication required
- **Chart.js** — interactive visualizations in the HTML report
- **Linear Regression** — trajectory projection per country per indicator
- **Min-Max Normalization** — standardizing all indicators to 0–100 scale

---

## 📈 Sample Results — Top 10 Countries in 2050

| Rank | Country | Score | 2024 Rank | Movement |
|---|---|---|---|---|
| 1 | 🇨🇳 China | 78.07 | #2 | ▲ 1 |
| 2 | 🇺🇸 United States | 67.08 | #1 | ▼ 1 |
| 3 | 🇰🇷 South Korea | 51.35 | #3 | — |
| 4 | 🇩🇪 Germany | 49.18 | #6 | ▲ 2 |
| 5 | 🇮🇳 India | 47.99 | #10 | ▲ 5 |
| 6 | 🇸🇬 Singapore | 47.85 | #4 | ▼ 2 |
| 7 | 🇦🇪 UAE | 47.50 | #13 | ▲ 6 |
| 8 | 🇨🇭 Switzerland | 45.57 | #7 | ▼ 1 |
| 9 | 🇸🇪 Sweden | 44.68 | #5 | ▼ 4 |
| 10 | 🇫🇷 France | 44.46 | #8 | ▼ 2 |

---

## 💡 Limitations & Future Work

- Military data relies on World Bank proxy indicators; SIPRI integration would improve accuracy
- Projection uses linear regression — more sophisticated models (ARIMA, LSTM) could improve forecast quality
- Geopolitical shocks (wars, pandemics) are not modeled
- Future versions could include UN voting alignment and soft power indices

---

## 👤 About the Author

**Believe** — Data Analyst based in Lagos, Nigeria  
Passionate about using data to tell stories that matter.

🔗 GitHub: [@Brezzy700](https://github.com/Brezzy700)  
🔗 LinkedIn: [Add your LinkedIn URL here]  

---

## 📄 License

MIT License — free to use, share, and build on with attribution.

---

*Built with Python, curiosity, and World Bank data. No opinion. Just numbers.*
