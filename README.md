# Debt Sustainability Simulator

**Skills:** Python (pandas, Plotly) · Streamlit · IMF WEO data · debt dynamics · scenario analysis

**Keywords:** Sovereign debt · Debt sustainability analysis · Macroeconomic modeling · Stress testing · Emerging markets

**[Live app](https://debt-sustainability-simulator-e9ubg42isrnqpa33nylg9a.streamlit.app)**

I wanted to compare two West African neighbors with very different currency setups: Ghana, with a floating cedi, and Côte d'Ivoire, whose CFA franc is pegged to the euro. The simulator projects debt-to-GDP under growth, interest rate, deficit and currency shocks, using IMF World Economic Outlook data (October 2026).

![Ghana vs. Côte d'Ivoire debt paths](assets/ghana_civ_debt_paths.svg)

**What I found**
- **Ghana's debt peaked at 92.7% of GDP in 2022,** the year it defaulted, then fell to 48.8% by 2025 through restructuring and high inflation
- **Côte d'Ivoire's debt rose steadily** from 37% in 2019 to about 57–60%, with no crisis
- **Most of Ghana's 2020–25 drop came from inflation.** High nominal growth relative to interest cut 73 points, but the cedi's collapse and other off-budget items added 39 back
- **Stress tests to 2035:** if every shock hits at once, Ghana goes from a 45% baseline to about 77%. Côte d'Ivoire goes from 46% to about 84%, because the peg means it can't inflate its debt away

![Ghana stress test](assets/ghana_stress_test.svg)

**Run it:**
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

**Notes:** the core equation is next year's debt = (1 + interest rate) ÷ (1 + nominal growth) × this year's debt − primary balance + other flows. I set "other flows" so the baseline matches the IMF path within 0.6 points through 2030. Data notes and caveats: [METHODOLOGY.md](METHODOLOGY.md).

## Pipeline

```mermaid
flowchart LR
    S0["IMF WEO<br/>Ghana and Côte d’Ivoire"]
    S1["Debt dynamics<br/>r, g, primary balance"]
    S2["Calibrate<br/>other flows"]
    S3["Shock scenarios<br/>to 2035"]
    S4["Streamlit app"]
    S0 --> S1 --> S2 --> S3 --> S4
```
