import streamlit as st
import pandas as pd

from models.scenario_engine import run_scenarios
from ui.dashboard import plot_debt, plot_interest

st.set_page_config(page_title="Debt Sustainability Dashboard", layout="wide")

st.title("Debt Sustainability Simulator")

# Country cases: IMF WEO (Oct 2026) history + scenario assumptions
CASES = {
    "Ghana": ("data/countries/GHA_baseline.csv", "data/countries/GHA_scenarios.csv"),
    "Côte d'Ivoire": ("data/countries/CIV_baseline.csv", "data/countries/CIV_scenarios.csv"),
    "Illustrative example": ("data/baseline_macro.csv", "data/shock_scenarios.csv"),
}

country = st.selectbox("Country", list(CASES.keys()))
baseline_path, shocks_path = CASES[country]

baseline = pd.read_csv(baseline_path)
shocks = pd.read_csv(shocks_path)

if country != "Illustrative example":
    st.caption(
        "History: IMF World Economic Outlook (Oct 2026). Scenario columns are nominal growth (%), "
        "effective interest rate (%), primary balance (% of GDP) and other debt-creating flows (% of GDP)."
    )
    st.dataframe(shocks, hide_index=True)

years = st.slider("Projection Horizon (Years)", 5, 30, 9)

df = run_scenarios(baseline, shocks, years)

st.subheader("Debt-to-GDP Projection")
plot_debt(df)

st.subheader("Interest Burden (% GDP)")
plot_interest(df)

st.subheader("Stabilization Metrics")
required = df.groupby("Scenario")["Required_Primary"].last().reset_index()
st.dataframe(required)

st.markdown("---")
st.write("Full Output Table")
st.dataframe(df)

