# Slate for THE DAYMARK — Wednesday 25 November 2026.
# Every fact below was verified on Reuters/AP/official pages in the
# 2026-11-25 wire sweeps (rounds 1-3). Nothing unverified is printed.

HEROES = [
    dict(n=1, region="ASIA", field="SPACE", chip="CONFIRMED",
         head="SHENZHOU-24 DOCKS AT TIANGONG WITH THE FIRST PAKISTANI IN ORBIT",
         deck="Tang Hongbo, Wu Yi and Muhammad Zeeshan Ali lift off from Jiuquan at 08:18; docked 11:56 Beijing.",
         banner="DOCKED 11:56 CST — CONFIRMED", scene="rocket"),
    dict(n=2, region="AMERICAS", field="TRADE", chip="REPORTED",
         head="TARIFFS ON 14 PARTNERS, CHINA +20% ON TOP",
         deck="15% caps for EU, Japan, Korea, Taiwan; Mexico, Norway spared.",
         banner="14 TARGETS · 16 PROBED", scene="tariffs"),
    dict(n=3, region="EUROPE", field="WAR", chip="CONFIRMED",
         head="RUSSIAN STRIKE BLACKS OUT FIVE REGIONS",
         deck="DTEK halted, Poltava ablaze, Zaporizhzhia off-grid a 17th time in 2026.",
         banner="5 REGIONS DARK · 1 KILLED", scene="blackout"),
]

MIDS = [
    dict(n=4, region="MIDDLE EAST", field="ENERGY", chip="CLAIM",
         head="IRGC SAYS TWO TANKERS HIT MINES, BURNED AT HORMUZ",
         deck="JMIC has not confirmed mines; logs unknown projectiles.", fig="2 TANKERS"),
    dict(n=5, region="MIDDLE EAST", field="ENERGY", chip="OFFICIAL",
         head="JMIC KEEPS HORMUZ THREAT AT SEVERE, MINES “NOT CONFIRMED”",
         deck="Two fires from unknown projectiles; no mine confirmed.", fig="SEVERE"),
    dict(n=6, region="MIDDLE EAST", field="DIPLOMACY", chip="REPORTED",
         head="TEHRAN, VIA QATAR, OFFERS A 48-HOUR HORMUZ REOPENING",
         deck="Offer lands as the threat holds at SEVERE; no public acceptance yet.", fig="48H"),
    dict(n=7, region="ASIA", field="MARKETS", chip="CONFIRMED",
         head="ASIA SELLS OFF, KOSPI DOWN 5.3% IN ITS WORST INTRADAY FALL",
         deck="Taipei −5.1%, Nikkei −2.9%, MSCI APAC −2.3% as the tariff plan circulates.", fig="-5.3%"),
    dict(n=8, region="MIDDLE EAST", field="CONFLICT", chip="REPORTED",
         head="ISRAELI STRIKE KILLS HAMAS'S ABUELOUF, THREE OF HIS FAMILY",
         deck="Wife and two children among the dead in Beach camp, per Palestinian accounts.", fig="4 DEAD"),
    dict(n=9, region="MIDDLE EAST", field="RED SEA", chip="REPORTED",
         head="HOUTHIS RENEW THEIR THREAT AGAINST JEDDAH",
         deck="Fresh Wednesday warning on the Saudi Red Sea city; no attack reported.", fig="JEDDAH"),
    dict(n=10, region="MIDDLE EAST", field="RED SEA", chip="REPORTED",
         head="COALITION HITS HODEIDAH SIX TIMES, THEN SAADA AND AMRAN",
         deck="Six-plus strikes across three governorates as the Jeddah warning circulated.", fig="6+ STRIKES"),
    dict(n=11, region="EUROPE", field="COST OF LIVING", chip="OFFICIAL",
         head="UK ENERGY CAP JUMPS 26% TO £2,166 FOR SOME 20M HOUSEHOLDS",
         deck="Ofgem's quarterly cap resets the typical bill before winter.", fig="£2,166"),
    dict(n=12, region="AMERICAS", field="INFLATION", chip="OFFICIAL",
         head="US CORE PCE RUNS AT 3.3% YEAR ON YEAR, ABOVE THE 3.2% CONSENSUS",
         deck="Prices land hot as growth and jobs figures also beat forecasts.", fig="+3.3%"),
    dict(n=13, region="OCEANIA", field="INFLATION", chip="OFFICIAL",
         head="AUSTRALIAN CPI AT 4.9% AS ELECTRICITY CLIMBS 25.2%",
         deck="Power alone rose a quarter year on year, the ABS reports.", fig="+4.9%"),
    dict(n=14, region="EUROPE", field="DIPLOMACY", chip="REPORTED",
         head="WESTERN BALKANS SUMMIT OPENS, SERBIA ABSENT",
         deck="Belgrade stays away; enlargement tops the agenda.", fig="SERBIA OUT"),
    dict(n=15, region="AFRICA", field="CRIME", chip="OFFICIAL",
         head="NIGERIA SEIZES 1.5 TONNES OF METH, DETAINS FIVE MEXICANS",
         deck="Five Mexican nationals arrested over the Wednesday haul.", fig="$227M"),
]

ALSO = [
    (16, "EUROPE", "ES", "Puigdemont to return to Spain Dec 12, ending exile"),
    (17, "EUROPE", "RU", "Kremlin rejects Johnson token-force call"),
    (18, "MIDDLE EAST", "JO", "Jordan: death sentence in officer killing"),
    (19, "MIDDLE EAST", "IQ", "Iraq court backs federal troops on Kurdistan borders"),
    (20, "AMERICAS", "CO", "Cartagena: hostages freed, 1 captor dead"),
    (21, "OCEANIA", "SB", "Australia–Solomon Islands security pact signed"),
    (22, "EUROPE", "GB", "Fairfield Review: 0/14 Met reforms on track, 389pp"),
    (23, "ASIA", "BD", "Bangladesh garment wage set at 17,000 taka, +36%"),
    (24, "ASIA", "KR", "Seoul strike off: 2,212 cuts shelved, 500 hires"),
    (25, "ASIA", "ID", "Pongkor mine: 3 bodies out, 23 of 26 still trapped"),
    (26, "ASIA", "IN", "India unveils $1.2bn equipment incentive plan"),
    (27, "OCEANIA", "AU", "Flinders Island fire warning, 3,000–4,000 ha"),
    (28, "AFRICA", "ZA", "Ramaphosa wins Farmgate court ruling"),
    (29, "GLOBAL", "GL", "OPEC+ review by year-end; meets Nov 29"),
    (30, "EUROPE", "BG", "Bulgaria migrant boat: 35 aboard, first in months"),
    (31, "ASIA", "CN", "China urges Dutch fairness amid Nexperia row"),
    (32, "ASIA", "CN", "Huawei rejects Wed — the verdict was Tuesday"),
    (33, "MIDDLE EAST", "SA", "Houthis claim Ras Tanura attack; 4 drones downed"),
    (34, "AMERICAS", "US", "US Q3 growth revised up to 4.3% from 3.4%"),
    (35, "AMERICAS", "US", "US jobless claims fall 13,000 to 189,000"),
    (36, "ASIA", "JP", "Japan services PPI +4.2% y/y in October (BOJ)"),
]

REGION_COUNTS = "ASIA 9 · MIDDLE EAST 9 · EUROPE 7 · AMERICAS 5 · OCEANIA 3 · AFRICA 2 · GLOBAL 1 = 36 STORIES"

TICKERS = [("KOSPI", "−5.3%"), ("TAIEX", "−5.1%"), ("NIKKEI", "−2.9%"),
           ("MSCI APAC", "−2.3%"), ("S&P FUT", "−2.1%"), ("CHINA TARIFF", "+20%")]

RAIL = [("+20%", "CHINA TARIFF, ON TOP OF ~25%"),
        ("48h", "TEHRAN'S HORMUZ OFFER VIA QATAR"),
        ("17th", "ZAPORIZHZHIA OFF-GRID TIME IN 2026"),
        ("23/26", "STILL TRAPPED AT PONGKOR MINE"),
        ("£2,166", "UK ENERGY CAP · 20M HOMES"),
        ("189k", "US JOBLESS CLAIMS, −13K")]

TIMELINE = [("00:18", "SHENZHOU-24 LIFTS OFF, JIUQUAN"),
            ("03:56", "DOCKS AT TIANGONG"),
            ("05:30", "TAIPEI CLOSES −5.1%"),
            ("06:30", "KOSPI CLOSES −5.3%"),
            ("09:00", "OFGEM SETS CAP £2,166"),
            ("13:30", "US DATA: GDP 4.3% · PCE +3.3%")]

DATE_CHECK = [
    ("Riyadh PIF tower strike", "TUE"), ("Huang returns to Nvidia", "MON"),
    ("COP31 ends, no deal", "SUN"), ("Senegal AFCON reinstated (CAS)", "TUE"),
    ("Chen Jining probe", "TUE"), ("China spying death sentence", "MON 23"),
    ("Cikande fire toll 26", "CONFIRMED TUE"), ("Myanmar landmine toll", "RELEASED TUE"),
    ("Madrid 5–1 PSV (UCL)", "TUE EVENING CET"),
]

# pin positions (x, y) on the world map for all 36 stories
PINS = {1: (0.79, 0.36), 2: (0.13, 0.34), 3: (0.565, 0.12), 4: (0.63, 0.35),
        5: (0.65, 0.47), 6: (0.62, 0.55), 7: (0.815, 0.31), 8: (0.545, 0.40),
        9: (0.565, 0.58), 10: (0.52, 0.49), 11: (0.435, 0.115), 12: (0.16, 0.30),
        13: (0.87, 0.80), 14: (0.50, 0.23), 15: (0.46, 0.60),
        16: (0.465, 0.17), 17: (0.60, 0.08), 18: (0.56, 0.44), 19: (0.585, 0.315),
        20: (0.19, 0.54), 21: (0.905, 0.70), 22: (0.45, 0.07), 23: (0.72, 0.44),
        24: (0.835, 0.26), 25: (0.755, 0.68), 26: (0.685, 0.46), 27: (0.875, 0.88),
        28: (0.52, 0.80), 29: (0.50, 0.145), 30: (0.535, 0.19), 31: (0.775, 0.30),
        32: (0.795, 0.41), 33: (0.635, 0.465), 34: (0.145, 0.25), 35: (0.175, 0.21),
        36: (0.825, 0.285)}
