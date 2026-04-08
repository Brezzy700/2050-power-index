"""
===============================================================
  THE 2050 POWER INDEX — Phase A: Data Collection
  Author: Believe (GitHub: Brezzy700)
  Description: Pulls real-world data from the World Bank API
               across 6 superpower pillars for 50+ countries
               spanning 2000–2023.
===============================================================
"""

import requests
import pandas as pd
import time
import os

# ── OUTPUT FOLDER ──────────────────────────────────────────
OUTPUT_DIR = "power_index_data"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── 50 COUNTRIES (ISO3 codes) ───────────────────────────────
COUNTRIES = [
    "USA", "CHN", "IND", "DEU", "GBR", "FRA", "JPN", "RUS", "BRA", "CAN",
    "AUS", "KOR", "IDN", "SAU", "TUR", "MEX", "ZAF", "NGA", "EGY", "ETH",
    "ARG", "PAK", "BGD", "VNM", "PHL", "THA", "IRN", "ISR", "POL", "NLD",
    "ESP", "ITA", "SWE", "NOR", "CHE", "SGP", "MYS", "ARE", "QAT", "KEN",
    "GHA", "TZA", "CIV", "AGO", "COD", "UKR", "PRT", "BEL", "AUT", "DNK"
]

YEARS = list(range(2000, 2024))  # 2000 to 2023

# ── WORLD BANK INDICATORS PER PILLAR ───────────────────────
# Format: { "column_name": "WB_indicator_code" }

INDICATORS = {

    # 🏦 PILLAR 1 — Economic Power
    "gdp_usd":              "NY.GDP.MKTP.CD",       # GDP (current US$)
    "gdp_growth_pct":       "NY.GDP.MKTP.KD.ZG",    # GDP growth rate (%)
    "gdp_per_capita":       "NY.GDP.PCAP.CD",        # GDP per capita (US$)
    "trade_pct_gdp":        "NE.TRD.GNFS.ZS",        # Trade (% of GDP)
    "debt_pct_gdp":         "GC.DOD.TOTL.GD.ZS",     # Central govt debt (% GDP)
    "fdi_inflows_usd":      "BX.KLT.DINV.CD.WD",     # FDI net inflows (US$)

    # 🎓 PILLAR 2 — Human Capital
    "hdi_edu_index":        "SE.XPD.TOTL.GD.ZS",     # Govt expenditure on edu (% GDP)
    "youth_population_pct": "SP.POP.1564.TO.ZS",      # Working age pop (% of total)
    "literacy_rate":        "SE.ADT.LITR.ZS",          # Adult literacy rate (%)
    "life_expectancy":      "SP.DYN.LE00.IN",          # Life expectancy at birth
    "population_total":     "SP.POP.TOTL",             # Total population

    # 💻 PILLAR 3 — Tech & Innovation
    "rnd_pct_gdp":          "GB.XPD.RSDV.GD.ZS",     # R&D expenditure (% of GDP)
    "internet_users_pct":   "IT.NET.USER.ZS",          # Internet users (% of pop)
    "mobile_subs_per100":   "IT.CEL.SETS.P2",          # Mobile subscriptions per 100
    "patent_applications":  "IP.PAT.RESD",             # Patent applications, residents
    "high_tech_exports_pct":"TX.VAL.TECH.MF.ZS",       # High-tech exports (% mfg exports)

    # ⚔️ PILLAR 4 — Military Strength (proxy via World Bank)
    "military_spend_pct_gdp": "MS.MIL.XPND.GD.ZS",   # Military expenditure (% GDP)
    "military_spend_usd":     "MS.MIL.XPND.CD",        # Military expenditure (US$)

    # 🌐 PILLAR 5 — Geopolitical Influence
    "exports_usd":           "NE.EXP.GNFS.CD",         # Exports of goods & services (US$)
    "imports_usd":           "NE.IMP.GNFS.CD",          # Imports of goods & services (US$)
    "remittances_usd":       "BX.TRF.PWKR.CD.DT",      # Personal remittances received (US$)
    "tourist_arrivals":      "ST.INT.ARVL",              # International tourist arrivals

    # 🌱 PILLAR 6 — Climate Resilience
    "renewable_energy_pct":  "EG.FEC.RNEW.ZS",         # Renewable energy (% total energy)
    "co2_per_capita":        "EN.ATM.CO2E.PC",          # CO2 emissions per capita
    "forest_area_pct":       "AG.LND.FRST.ZS",          # Forest area (% of land area)
    "access_clean_fuels_pct":"EG.CFT.ACCS.ZS",          # Access to clean fuels (% pop)
}

# ── WORLD BANK API FETCH FUNCTION ──────────────────────────

def fetch_wb_indicator(indicator_code, countries, years):
    """
    Fetches a single World Bank indicator for all countries and years.
    Returns a clean DataFrame with columns: country, year, value
    """
    country_str = ";".join(countries)
    year_str    = f"{min(years)}:{max(years)}"
    url = (
        f"https://api.worldbank.org/v2/country/{country_str}"
        f"/indicator/{indicator_code}"
        f"?date={year_str}&format=json&per_page=5000"
    )

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        data = response.json()

        # World Bank returns [metadata, data_list]
        if len(data) < 2 or not data[1]:
            print(f"  ⚠️  No data returned for {indicator_code}")
            return pd.DataFrame()

        records = []
        for entry in data[1]:
            records.append({
                "country_code": entry["countryiso3code"],
                "country_name": entry["country"]["value"],
                "year":         int(entry["date"]),
                "value":        entry["value"]  # None if missing
            })

        df = pd.DataFrame(records)
        df = df[df["year"].isin(years)]
        df = df.dropna(subset=["country_code"])
        df = df[df["country_code"].isin(countries)]
        return df

    except Exception as e:
        print(f"  ❌ Error fetching {indicator_code}: {e}")
        return pd.DataFrame()


# ── MAIN DATA COLLECTION LOOP ───────────────────────────────

def collect_all_data():
    print("=" * 60)
    print("  🌍 2050 POWER INDEX — Data Collection Starting")
    print("=" * 60)
    print(f"  Countries : {len(COUNTRIES)}")
    print(f"  Years     : {min(YEARS)} – {max(YEARS)}")
    print(f"  Indicators: {len(INDICATORS)}")
    print("=" * 60)

    all_frames = []

    for col_name, wb_code in INDICATORS.items():
        print(f"\n📡 Fetching: {col_name}  [{wb_code}]")
        df = fetch_wb_indicator(wb_code, COUNTRIES, YEARS)

        if df.empty:
            print(f"  ↳ Skipped (no data)")
            continue

        df = df.rename(columns={"value": col_name})
        all_frames.append(df[["country_code", "country_name", "year", col_name]])
        print(f"  ✅ {len(df)} rows collected")

        # Be polite to the API — small delay between calls
        time.sleep(0.8)

    # ── MERGE ALL INDICATORS INTO ONE WIDE TABLE ──────────
    print("\n\n🔗 Merging all indicators into master dataset...")

    if not all_frames:
        print("❌ No data collected. Check your internet connection.")
        return

    master_df = all_frames[0][["country_code", "country_name", "year"]].drop_duplicates()

    for df in all_frames:
        col = [c for c in df.columns if c not in ["country_code", "country_name", "year"]][0]
        master_df = master_df.merge(
            df[["country_code", "year", col]],
            on=["country_code", "year"],
            how="left"
        )

    master_df = master_df.sort_values(["country_code", "year"]).reset_index(drop=True)

    # ── SAVE OUTPUTS ──────────────────────────────────────
    csv_path  = os.path.join(OUTPUT_DIR, "power_index_raw.csv")
    xlsx_path = os.path.join(OUTPUT_DIR, "power_index_raw.xlsx")

    master_df.to_csv(csv_path, index=False)
    master_df.to_excel(xlsx_path, index=False)

    print("\n" + "=" * 60)
    print("  ✅ DATA COLLECTION COMPLETE")
    print("=" * 60)
    print(f"  Rows      : {len(master_df):,}")
    print(f"  Columns   : {len(master_df.columns)}")
    print(f"  Countries : {master_df['country_code'].nunique()}")
    print(f"  CSV saved : {csv_path}")
    print(f"  XLSX saved: {xlsx_path}")
    print("=" * 60)

    # ── QUICK QUALITY REPORT ──────────────────────────────
    print("\n📊 Data Completeness Report (% non-null per column):\n")
    completeness = (master_df.notna().mean() * 100).round(1)
    for col, pct in completeness.items():
        bar   = "█" * int(pct // 5) + "░" * (20 - int(pct // 5))
        flag  = "✅" if pct >= 70 else ("⚠️ " if pct >= 40 else "❌")
        print(f"  {flag} {col:<30} {bar} {pct}%")

    print("\n🚀 Next step: Run power_index_model.py (Phase B) to build scores!")
    return master_df


# ── ENTRY POINT ─────────────────────────────────────────────
if __name__ == "__main__":
    df = collect_all_data()
