# Screening economics replication packages for random number sequences

Of 200 eligible Harvard Dataverse deposits, 105 had values we could check for selected Stata and R random number sequences. We found zero matches in 2,882,658 windows. The scanner recovered all ten planted examples. Changing the seed, reordering rows or transforming the numbers can hide a sequence. A match could also arise in a legitimate simulation.

Two other checks left 1,726 records unresolved across 137 deposits. These comprised 1,535 input references and 191 pairs of columns. We did not establish errors, misconduct or a replication failure rate.

![Coverage of the screening checks](figures/econ_replication_eli5_card.png)

Read the [report](ECON_REPLICATION_AUDIT.md), [protocol](PROTOCOL_FROZEN.md) and [second review](referee/REFEREE_R2_CODEX.md). Ricardo Pinho directed the study. AI agents carried out the analysis and independent computational checks. No expert peer review is claimed.

## Verification

Run `python3 verify.py` in this directory with Python 3.10 or later. It checks the public aggregate arithmetic, protocol digest, controls and privacy result. The [summary](results/summary.json) records coverage limits.

The analysis source in [src](src/) documents the methods. The full verifier in src/referee.py ran on the private evidence. Deposit identifiers, source files, the collection roster, the masked ledger and local inputs are withheld to avoid exposing individual packages through unresolved flags. The public check cannot recreate that sample or independently rerun the deposit-level scan. The original privacy report covers the named report files, figures, results and referee documents. Its positive controls test text, image pixels and metadata.

Code is MIT licensed. Documentation and aggregate results are CC BY 4.0 under the [repository license](LICENSE).
