#!/usr/bin/env python3
"""Reproduce the 2024-2026 common-calendar-window serious-only openFDA FAERS audit."""

import json
import math
import os
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import urlopen

from scipy.stats import fisher_exact

FDA_API = "https://api.fda.gov/drug/event.json"
BRANDS = ["Mounjaro", "Zepbound", "Ozempic", "Wegovy"]
DATE_FILTER = "receivedate:[20240101 TO 20261231]"
SIGNALS = {
    "naion_narrow": [
        "Ischaemic optic neuropathy",
        "Optic ischaemic neuropathy",
        "Non-arteritic anterior ischaemic optic neuropathy",
    ],
    "optic_comp": [
        "Ischaemic optic neuropathy",
        "Optic ischaemic neuropathy",
        "Non-arteritic anterior ischaemic optic neuropathy",
        "Blindness",
    ],
    "gastroparesis": ["Gastroparesis", "Impaired gastric emptying"],
    "incorrect_dose": ["Incorrect dose administered"],
    "dysesthesia_skin": [
        "Dysaesthesia",
        "Hyperaesthesia",
        "Allodynia",
        "Paraesthesia",
        "Skin burning sensation",
    ],
    "pancreatitis": ["Pancreatitis", "Pancreatitis acute"],
    "suicidal_ideation": ["Suicidal ideation"],
    "tachycardia_hr": [
        "Heart rate increased",
        "Tachycardia",
        "Palpitations",
        "Sinus tachycardia",
    ],
    "vomiting": ["Vomiting"],
    "dehydration_aki": ["Dehydration", "Acute kidney injury"],
}


def fetch_total(search: str):
    params = {"search": search, "limit": 1}
    if api_key := os.environ.get("OPENFDA_API_KEY"):
        params["api_key"] = api_key
    time.sleep(0.28)
    try:
        with urlopen(f"{FDA_API}?{urlencode(params)}", timeout=30) as resp:
            data = json.load(resp)
            return data["meta"]["results"]["total"], data["meta"]["last_updated"]
    except HTTPError as err:
        if err.code == 404:
            return 0, None
        raise


def ror_ci(a: int, b: int, c: int, d: int):
    if min(a, b, c, d) == 0:
        a, b, c, d = a + 0.5, b + 0.5, c + 0.5, d + 0.5
    ror = (a * d) / (b * c)
    se = math.sqrt(1 / a + 1 / b + 1 / c + 1 / d)
    lo = math.exp(math.log(ror) - 1.959964 * se)
    hi = math.exp(math.log(ror) + 1.959964 * se)
    return ror, lo, hi


def main():
    totals = {}
    dates = set()
    for brand in BRANDS:
        q = f'patient.drug.drugcharacterization:1 AND patient.drug.medicinalproduct:"{brand.upper()}" AND {DATE_FILTER} AND serious:1'
        n, dt = fetch_total(q)
        totals[brand] = n
        if dt:
            dates.add(dt)

    out = {"index_dates": sorted(dates), "totals_2024_2026_serious": totals, "signals": {}}
    for key, terms in SIGNALS.items():
        pt = " OR ".join(f'"{t}"' for t in terms)
        counts = {}
        for brand in BRANDS:
            q = f'(patient.drug.drugcharacterization:1 AND patient.drug.medicinalproduct:"{brand.upper()}" AND {DATE_FILTER} AND serious:1) AND patient.reaction.reactionmeddrapt.exact:({pt})'
            n, dt = fetch_total(q)
            counts[brand] = n
            if dt:
                dates.add(dt)
        pairs = {
            "pooled": (
                counts["Mounjaro"] + counts["Zepbound"],
                totals["Mounjaro"] + totals["Zepbound"],
                counts["Ozempic"] + counts["Wegovy"],
                totals["Ozempic"] + totals["Wegovy"],
            ),
            "weight_loss": (counts["Zepbound"], totals["Zepbound"], counts["Wegovy"], totals["Wegovy"]),
            "diabetes": (counts["Mounjaro"], totals["Mounjaro"], counts["Ozempic"], totals["Ozempic"]),
        }
        res = {"counts": counts}
        for pname, (t_ev, t_tot, s_ev, s_tot) in pairs.items():
            ror, lo, hi = ror_ci(t_ev, t_tot - t_ev, s_ev, s_tot - s_ev)
            _, pval = fisher_exact([[t_ev, t_tot - t_ev], [s_ev, s_tot - s_ev]])
            res[pname] = {
                "ror": round(ror, 4),
                "ci95": [round(lo, 4), round(hi, 4)],
                "p": pval,
                "t_ev": t_ev,
                "t_tot": t_tot,
                "s_ev": s_ev,
                "s_tot": s_tot,
            }
        out["signals"][key] = res

    out_path = Path(__file__).with_name("common_window_2024_2026_serious.json")
    out_path.write_text(json.dumps(out, indent=2) + "\n")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
