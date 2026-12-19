from collections import Counter, defaultdict
from math import sqrt
from pathlib import Path
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from scipy.stats import beta, norm

from frame import save

def read(path):
    return json.loads(Path(path).read_text())

def rates(k,n):
    if not n:
        return {"packages_with_flag":k,"packages_evaluated":n,"proportion":None,
                "wilson_95":None,"clopper_pearson_95":None}
    z = norm.ppf(.975)
    p = k/n
    divisor = 1+z*z/n
    center = (p+z*z/(2*n))/divisor
    half = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/divisor
    return {"packages_with_flag":k,"packages_evaluated":n,"proportion":p,
            "wilson_95":[max(0,center-half),min(1,center+half)],
            "clopper_pearson_95":[0 if k == 0 else float(beta.ppf(.025,k,n-k+1)),
                                  1 if k == n else float(beta.ppf(.975,k+1,n-k))]}

def summarize():
    selection = read("private/selection.json")
    selected = set(selection["selected"])
    records = {i:read(Path("private/deposits")/f"{i:05d}"/"evidence.json") for i in selection["screened"]}
    frame = read("private/frame.json")
    controls = read("results/rng_controls.json")
    run = read("private/rng_run_summary.json")
    key = read("private/dossier_key.json")
    decisions = read("private/adjudication.json")
    counts = Counter()
    limitations = Counter()
    screened_limitations = Counter()
    evaluated = defaultdict(set)
    flagged = defaultdict(set)
    unresolved = set()
    cases_by_kind = defaultdict(Counter)
    for rank, record in records.items():
        screened_limitations.update(record["limitations"])
        if rank not in selected:
            continue
        ct = record["counts"]
        counts.update(ct)
        limitations.update(record["limitations"])
        for kind, field in {"rng":"rng_windows","duplicate":"compared_pairs",
                            "summary_feasibility":"summary_rows","summary_link":"linked_summary_rows",
                            "artifact":"code_files"}.items():
            if ct.get(field,0):
                evaluated[kind].add(rank)
    for d in decisions:
        rank = key[d["blind"]]["rank"]
        kind = d["kind"]
        if kind in ("missing_input","restricted_input"):
            kind = "artifact"
        cases_by_kind[kind][d["status"]] += 1
        flagged[kind].add(rank)
        if d["status"] == "unresolved":
            unresolved.add(rank)
    if run["packages"] != len(evaluated["rng"]):
        raise ValueError("RNG evaluated denominator failed reconciliation")
    for kind, cases in flagged.items():
        if not cases <= evaluated[kind]:
            raise ValueError(f"flag outside evaluated set: {kind}")
    return {
        "archive_window":[2020,2026],"sampling_seed":20261217,"target_packages":200,
        "frame_count":len(frame),
        "frame_collections":len({alias for row in frame for alias in row["collections"]}),
        "contributing_collections":len({alias for rank in selected for alias in frame[rank]["collections"]}),
        "deposits_attempted":len(records),
        "deposits_screened":sum(x["status"] in ("eligible","no_usable_table_and_script") for x in records.values()),
        "eligible_packages":len(selected),
        "minimum_sample_met":len(selected)>=150,
        "target_met":len(selected)>=200,
        "screening_outcomes":dict(Counter(x["status"] for x in records.values())),
        "counts":dict(counts),"limits_selected":dict(limitations),"limits_all_screened":dict(screened_limitations),
        "bytes_downloaded_screened":sum(x.get("downloaded_bytes",0) for x in records.values()),
        "rng_controls":controls,"rng_matched_windows":run["matched_windows"],
        "package_screen_flag_rates":{k:rates(len(flagged[k]),len(evaluated[k])) for k in
                                     ("rng","duplicate","summary_feasibility","summary_link","artifact")},
        "packages_with_any_screen_flag":len(set().union(*flagged.values())),
        "candidate_decisions_by_check":dict(cases_by_kind),
        "candidate_decisions":dict(Counter(d["status"] for d in decisions)),
        "packages_with_unresolved_candidates":len(unresolved),
        "confirmed_unexplained_discrepancies":None,
        "underlying_discrepancy_prevalence":None,
        "inference_scope":"bounded package-level screening flags conditional on evaluability",
    }

LABELS = {"rng":"RNG stream match","duplicate":"Exact or affine columns",
          "summary_feasibility":"Printed summary feasibility","summary_link":"Linked summary mismatch",
          "artifact":"Input reference for review"}

def plot(summary):
    plt.rcParams.update({"font.family":"DejaVu Sans","axes.spines.top":False,"axes.spines.right":False,
                         "axes.labelcolor":"#35435a","text.color":"#162541","xtick.color":"#35435a"})
    fig = plt.figure(figsize=(12.0,6.6), facecolor="#ffffff")
    ax = fig.add_axes([.32,.25,.49,.48])
    fig.text(.055,.90,"What the archive screens flagged",fontsize=28,weight="bold")
    fig.text(.057,.835,f'{summary["eligible_packages"]} eligible deposits  ·  Package-level rates among deposits evaluable for each check',
             fontsize=12,color="#41536d")
    fig.text(.057,.095,"Dots show observed proportions. Lines show two-sided 95% Wilson intervals.",
             fontsize=11,color="#41536d")
    fig.text(.057,.056,"Flags can reflect documented methods or access conditions. Unresolved cases remain open.",
             fontsize=11,color="#41536d")
    rows = list(summary["package_screen_flag_rates"].items())
    for i,(key,row) in enumerate(rows):
        at = len(rows)-1-i
        p = row["proportion"]
        n = row["packages_evaluated"]
        if p is None:
            ax.text(.02,at,"No evaluable deposits",va="center",color="#66768b",fontsize=10)
        else:
            lo,hi = row["wilson_95"]
            ax.plot([lo,hi],[at,at],color="#267e86",lw=2.3,solid_capstyle="round")
            ax.scatter(p,at,color="#00646f",s=65,zorder=4,clip_on=False,edgecolors="white",linewidths=.9)
        ax.text(1.045,at,f'{row["packages_with_flag"]} / {n}',ha="left",va="center",fontsize=12,clip_on=False)
    ax.set(yticks=list(range(len(rows))),yticklabels=[LABELS[k] for k,_ in rows[::-1]],
           xlim=(0,1),ylim=(-.55,len(rows)-.45),xlabel="Share of evaluable deposits")
    ax.xaxis.set_major_formatter(PercentFormatter(1))
    ax.tick_params(axis="y",length=0,pad=12,labelsize=11)
    ax.grid(axis="x",alpha=.22)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    fig.savefig("figures/econ_replication_audit.png",dpi=210)
    plt.close(fig)

    cream,ink,blue = "#f5f1e9","#182743","#1c6370"
    fig = plt.figure(figsize=(9.8,6.15),facecolor=cream)
    fig.text(.075,.865,"THE ARCHIVE AUDIT",color=blue,fontsize=13,weight="bold")
    fig.text(.072,.71,"Can we check the\ndata behind the paper?",fontsize=34,weight="bold",color=ink,linespacing=1.04)
    left = f'{summary["eligible_packages"]:,}'
    right = f'{summary["packages_with_any_screen_flag"]:,}'
    fig.text(.075,.447,left,fontsize=49,weight="bold",color=ink)
    fig.text(.52,.447,right,fontsize=49,weight="bold",color=ink)
    fig.text(.078,.375,"public packages checked",fontsize=12,color=blue,weight="bold")
    fig.text(.523,.375,"packages with a flag",fontsize=12,color=blue,weight="bold")
    fig.add_artist(plt.Line2D([.078,.92],[.308,.308],transform=fig.transFigure,color="#b9c4c3",lw=1.2))
    fig.text(.078,.209,"A flag can have a straightforward explanation.",fontsize=15,weight="bold",color=ink)
    fig.text(.078,.11,"Some files contain planned simulations or use data that\nrequire permission. Other flags need a closer look.",
             color=ink,fontsize=12.5,linespacing=1.35)
    fig.savefig("figures/econ_replication_eli5_card.png",dpi=210,facecolor=cream)
    plt.close(fig)

def write_report(s):
    r = s["package_screen_flag_rates"]
    counts = s["counts"]
    decisions = s["candidate_decisions"]
    controls = s["rng_controls"]
    def interval(xs):
        return "—" if xs is None else f"{xs[0]:.1%}–{xs[1]:.1%}"
    def proportion(p):
        return "—" if p is None else f"{p:.1%}"
    tbl = "\n".join(f"| {LABELS[k]} | {v['packages_with_flag']} / {v['packages_evaluated']} | {proportion(v['proportion'])} | {interval(v['wilson_95'])} | {interval(v['clopper_pearson_95'])} |" for k,v in r.items())
    breakdown = "\n".join(f"| {LABELS[k]} | {sum(s['candidate_decisions_by_check'].get(k,{}).values()):,} | {s['candidate_decisions_by_check'].get(k,{}).get('unresolved',0):,} |" for k in r)
    access_pending = s["deposits_attempted"] - s["deposits_screened"]
    sampling_note = ("The study reached the frozen target." if s["target_met"] else
                     "The study remains below the 200-deposit target.")
    if access_pending:
        sampling_note += f" There were {access_pending:,} additional rank attempts without completed eligibility assessment."
    text = f"""# Auditing Public Economics Replication Archives: Deep Stata/R RNG Forensics and Internal Data Discrepancies Across Top Economics Journals

### Abstract

A frozen protocol ranked {s['frame_count']:,} released deposits from {s['frame_collections']} economics journal collections on Harvard Dataverse. Inspection reached {s['eligible_packages']:,} eligible deposits after screening {s['deposits_screened']:,} in seeded order. The checks looked for direct pseudorandom sequences, identical or affinely related numeric columns, inconsistent printed summaries, and referenced inputs requiring review. {s['packages_with_any_screen_flag']:,} deposits triggered at least one screen. The blinded decision rules left candidates unresolved in {s['packages_with_unresolved_candidates']:,} deposits. Underlying discrepancy prevalence remains unestimated.

### Sample and scope

The unit was a dated archive deposit. The date window covered 2020 through December 17, 2026. The public search enumerated journal collections and the access endpoint supplied released files at pinned dataset versions. The study included a deposit when inspection found both a readable replication script and a usable table. Large archives, restricted files, unsupported formats, and analysis caps reduced coverage. The sample describes bounded inspection of eligible public deposits in the verified collections, with unknown coverage of the wider literature. The study used the documented public endpoints and did not execute archive scripts. [Search API](https://guides.dataverse.org/en/latest/api/search.html) · [Data Access API](https://guides.dataverse.org/en/latest/api/dataaccess.html)

The screen processed {counts.get('table_files',0):,} tabular files, {counts.get('tables',0):,} tables or spreadsheet sheets, {counts.get('examined_rows',0):,} table rows, {counts.get('code_files',0):,} scripts, and {counts.get('readme_files',0):,} README files. {sampling_note} Deposits without both usable materials under the caps were outside the analyzed sample. Static checks can identify a reference that needs inspection, but determining whether a package runs end to end would require a suitable environment and access to its inputs.

### Prespecified screens

- **Random streams.** The compiled scanner compared eight consecutive stored values at binary32 precision under Stata KISS32 and MT64, with 110 seeds per generator, and one R default Mersenne Twister seed. It searched zero-based offsets through 4,999,999. It recovered {controls['recovered']} of {controls['positive_controls']} injections and produced {controls['false_positive_windows']} hits in {controls['negative_windows']:,} negative-control windows across {controls['negative_columns']} real measurement columns. Independent reference code generated the Stata injections and four comparisons passed against published Stata prefixes. Control sensitivity applies to the tested seeds, storage precision, draw order, and offsets. Transformed or reordered draws fall outside the validated conditions. [Stata random-number functions](https://www.stata.com/manuals/fnrandom-numberfunctions.pdf) · [Stata seed manual](https://www.stata.com/manuals/rsetseed.pdf) · [R RNG documentation](https://stat.ethz.ch/R-manual/R-devel/library/base/html/Random.html)
- **Identical and rescaled series.** The screen compared {counts.get('compared_pairs',0):,} pairs with identical finite-row support within tables or sheets. Wide tables can contain columns for different groups, regions, or periods. The check has limited coverage of long-format group comparisons, independently stored series, and near-duplicates outside the frozen tolerance.
- **Printed summaries.** The parser recognized {counts.get('summary_rows',0):,} summary rows. It linked {counts.get('linked_summary_rows',0):,} rows to complete readable source data with a matching observation count. Raw comparisons covered unweighted mean, standard deviation, minimum and maximum when identifiable. Specialized table formats, weighted summaries, estimates, and ambiguous analysis samples had limited coverage.
- **Replication inputs.** A static scan compared literal recognized input references with packaged filenames and recognized build outputs. It recorded documented confidential or licensed dependencies and explicit repository restrictions separately in the blinded decision ledger. Unresolved references may be generated intermediates, external public resources, working-directory conventions, or inputs missing from the public deposit.

### Screen frequencies

| Check | Flagged / evaluable | Observed | Wilson 95% | Clopper–Pearson 95% |
| --- | ---: | ---: | ---: | ---: |
{tbl}

The denominator changes with evaluability. Each numerator counts a deposit once per check, before adjudication. Binomial intervals summarize the observed coverage. Collection dependence, non-evaluability, inspection limits, and reviewer uncertainty remain outside these intervals.

### Candidate adjudication

| Check | Candidate records | Unresolved records |
| --- | ---: | ---: |
{breakdown}

The identity-masked decision rules recorded {decisions.get('declared_simulation',0):,} declared-simulation candidates, {decisions.get('documented_derivation',0):,} documented derivations, {decisions.get('documented_access_dependency',0):,} documented access dependencies, {decisions.get('repository_restriction',0):,} repository-restricted inputs, and {decisions.get('unresolved',0):,} unresolved candidates. A dossier may contain a series match, a pair of columns, a printed row, or a static reference. Case counts and package counts answer different questions. A deterministic reviewer applied the blinded rules. Case-level confirmation would require independent subject-matter review of provenance. Planned simulations and documented access conditions are outside the discrepancy outcome.

### Interpretation

The inspection establishes which flags the bounded tests detect, with explicit denominators and machine-verifiable controls. The results address screen frequencies. Discrepancy prevalence, end-to-end replication, and author intent remain outside the supported conclusions. A version-pinned audit, masked evidence, and a privacy-screened aggregate report support local reproduction of these scope-limited results.
"""
    Path("ECON_REPLICATION_AUDIT.md").write_text(text)

if __name__ == "__main__":
    s = summarize()
    save("results/summary.json",s)
    plot(s)
    write_report(s)
