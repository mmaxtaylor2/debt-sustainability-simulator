# Debt Sustainability Simulator

**[Live app](https://debt-sustainability-simulator-e9ubg42isrnqpa33nylg9a.streamlit.app)**

Projects a country's debt-to-GDP ratio under growth, interest rate, deficit and currency shocks, using the standard debt dynamics identity. It's applied to **Ghana vs. Côte d'Ivoire**: two West African neighbors with a floating cedi and a euro-pegged CFA franc. The data is IMF World Economic Outlook (October 2026).

![Ghana vs. Côte d'Ivoire debt paths](assets/ghana_civ_debt_paths.svg)

## Results

- **Ghana's debt peaked at 92.7% of GDP in 2022**, the year it defaulted, then fell to 48.8% by 2025 through restructuring and high inflation
- **Côte d'Ivoire's debt rose steadily** from 37% (2019) to about 58%, with no crisis
- **Ghana's 2020–25 decline was mostly inflation:** high nominal growth cut 73 points, but the cedi's collapse added 39 back
- **Stress tests to 2035:** Ghana rises from a 45% baseline to about 77% if every shock hits at once. Côte d'Ivoire rises from 46% to about 84%, because the peg rules out inflating debt away

![Ghana stress test](assets/ghana_stress_test.svg)

## How It Works

- **Core equation:** next year's debt = (1 + interest rate) / (1 + nominal growth) × this year's debt − primary balance + other flows
- **Calibration:** the "other flows" term (currency moves, arrears, off-budget items) is set so the baseline matches the IMF path within 0.6 points through 2030
- **Scenarios:** slower growth, higher rates, disinflation, a currency slide, and all of them combined

## Run It

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

```
data/countries/     Ghana and Côte d'Ivoire inputs (IMF WEO)
models/             debt dynamics and scenario engine
streamlit_app.py    app with a country selector
```

Full framework, data notes and caveats: [METHODOLOGY.md](METHODOLOGY.md)
