# Evidence, interface and validation — current integrated version

AI announcement: Codex assisted with development, analysis, testing and drafting; I own the analysis and my decision. The filing-language component uses Purdue GenAI Studio (`gpt-oss:120b` in the documented run). Education, not investment advice.

The earlier projects are preserved; [integrated.py](../Capstone/integrated.py) and [app.py](../Capstone/app.py) are the capstone repair. The valuation gate feeds a 5%-maximum VTI-funded **paper candidate** into the portfolio display. It does not estimate a direct-stock return or covariance, reoptimize the portfolio, or establish net mandate compliance.

## Locked Changed-Input Record — prediction and observed result

**Status:** The student prediction was committed to GitHub before the 12% WACC app run. The run and comparison are documented below. The student identifies the supplied AI-result and portfolio/system screenshots as part of the 12% run. They show the lower disposition panel, although the WACC control itself is not visible in those images.

**Changed input:** Adobe WACC, from 10% to 12%.

**AI-off prediction, verbatim:** “I changed WACC from 10% to 12%. Before running the app, I predict Adobe value will decrease; the valuation gate and ADBE paper weight will decrease; the ETF-only mix will increase; and the committee action will sell. I expect this because WACC decreases the value as it increases.”

**Immutable pre-run snapshot commit:** [c067926](https://github.com/guthrie5-hub/Capstone-Project/commit/c067926c3f283eb653288538541973518b409a88).

**Actual 12% output (from screenshots supplied in chat):** Adobe value $257.25/share; saved close $238.93/share; valuation margin 7.12% versus the assumed 20% gate; ETF-only base return 6.54%; ETF-only weights VTI/VXUS/BND/SGOV = 30%/5%/0%/65%; estimated annual volatility 5.47%; illustrative net after assumed 0.20 percentage-point cost = 6.34%. The screenshots also show the AI result and the lower portfolio/system disposition panel. The student identifies these as the 12% run; the WACC control is not visible in the images.

**Prediction comparison:** Adobe value decreases from the 10% baseline of $328.09 to $257.25 — matched. The margin falls from 27.18% to 7.12%, below the assumed 20% gate — gate prediction matched. The supplied lower panel shows the evidence-gated paper display at 30%/5%/0%/65%/0% for VTI/VXUS/BND/SGOV/ADBE. The ETF-only mix remains 30%/5%/0%/65%, so the prediction that it would increase did not match. The committee action shown is to defer funded investment, permit zero-capital research, and revise before decision use; it is not “sell,” and there is no existing funded ADBE position or sell-order output.

**Explanation / decision effect:** Increasing WACC from 10% to 12% lowers the discounted issuer value and margin of safety, so the direct-stock gate closes. The ETF optimizer does not use WACC, so its ETF-only weights stay unchanged. The scenario removes the ADBE paper candidate but does not authorize selling or change the no-funded-investment recommendation. The lower disposition panel is documented by the supplied screenshot; the WACC control is not visible.

## Evidence graph

| Claim / use | Component | Source / as-of | Convention / output | Test / result | Owner (proposed) | Reversal trigger |
|---|---|---|---|---|---|---|
| Adobe value supports a paper screen only | [FCFF](../Project%201/adobe_project1.py) | [Source record](../Project%201/adobe_project1_sources.md); Q3 statements Aug 28, 2026; saved close Sep 24 | USD millions / million shares → USD/share; $328.09 base, $238.93 price, 10% assumed WACC | Rerun; $288.49 at 11% matches prior [output](../Project%201/visible_output.md); 13% stress $231.97 | Issuer analyst | Refreshed price, cash flows or assumptions fail gate |
| Candidate is 5% and transfers from VTI | [integrated.py](../Capstone/integrated.py) | DCF output and saved price; project rules | (value − price)/value = 27.18%; threshold 20%, position cap 5%; overlay 25/5/0/65/5 | 13% WACC → −3.00% margin and 0% direct ADBE; prior gate and invalid-input checks recorded | Integration owner | Gate fails or candidate cap/universe not approved |
| ETF-only base passes gross objective | [portfolio.py](../Project%202/portfolio.py) | [Historical price input](../Project%202/prices.csv), adjusted monthly prices Oct 2021–Sep 2026, downloaded Oct 22 | Monthly arithmetic mean × 12; 30/5/0/65%, 6.54% gross, 5.47% volatility, 65% SGOV | Reproduced; prior three legacy checks recorded | Portfolio analyst | Data, mandate or assumptions change |
| Cost stress falls short of proposed net screen | Cost display | Same base; 0.20 percentage point is an assumption | 6.54% − 0.20% = 6.34%, below proposed 6.50% net condition; original objective was gross | Arithmetic check; no cost optimization | Portfolio analyst | Verified costs and defensible net assumptions support a different result |
| Filing-language evidence gate | [GenAI component](../Capstone/genai_component.py) in [web app](../Capstone/app.py) | Adobe Q3 FY2026 SEC release supplied at run time; Purdue GenAI Studio API | Classify whether excerpt supports the 35% GAAP-margin-as-guidance claim; exact-quote and status guard; human confirmation | `gpt-oss:120b` returned `unclear` on 2026-12-09 and quoted “non-GAAP operating margin of ~45.0%”; human-review box checked. Exact generated prompt was not retained. | Analyst / human reviewer | Invalid or unclear output blocks the paper candidate; supported output still cannot establish portfolio compliance |
| Defer funding and revise | Committee judgment | Above and unresolved overlay inputs | Paper only; no claim of overlay return or net feasibility | Gate stress and source checks; partner cold run; no claim of full model independent validation | Committee / independent reviewer | Reassess with current data, mandate, full exposures, costs and independent validation |

## Interface-risk register

| Interface | Expected contract | Actual / consequence | Response |
|---|---|---|---|
| Entity / weight | Direct ADBE explicitly admitted, total look-through exposure known | Base universe excludes ADBE; VTI may already contain it; position cap is direct only | Proposed mandate exception; unknown total exposure; no funded trade |
| Date / version | One decision date and information available by then; fixed version | Historical Oct 22 research snapshot uses Sep 24 ADBE close and ETF file downloaded Oct 22; local copy, no frozen commit | No claim of current price; verify source timing and freeze final commit |
| Currency / scale / sign | USD/share for both DCF and price; positive value and price; decimal weights | USD millions divided by millions of shares; ratio (value − price)/value; transfer direct weight from VTI | Input validation; disclose old price and denominator; no implied expected return |
| Frequency / return | Portfolio annualized arithmetic returns; no confusion with valuation upside | Monthly return mean × 12; margin is a cross-sectional valuation ratio, not annual return | Do not use margin as forecast or optimizer input |
| Price basis | Same security, date and adjusted/unadjusted definitions | ADBE saved close from secondary source; ETF adjusted monthly closes; dates differ | Recheck price and vendor adjustment basis before investment use |
| Scenario / model | One controlled input, consistent variables downstream | WACC sensitivity changes DCF then gate; ETF estimates unchanged | Report separately; no claim of joint factor scenario |
| Risk / covariance / cost | Post-overlay estimates and look-through required | No ADBE expected return, covariance, look-through or actual cost in engine | Unknown portfolio compliance; defer funding |

## Cross-component test — observed

**Test setup:** At the user-confirmed 10% WACC, the Adobe valuation clears its assumed 20% gate (historical margin 27.18%), while the investment component's base universe remains VTI/VXUS/BND/SGOV and direct ADBE is an unapproved exception. The GenAI filing check returned `unclear` for the 35% GAAP-margin-as-guidance claim.

**Observed disposition:** The paired app screenshots show an ETF-only mix of 30%/5%/0%/65%, an evidence-gated paper display of 30%/5%/0%/65%/0%, and committee action to defer funded investment, permit zero-capital research, and revise before decision use. The unclear evidence result blocks the direct candidate while the ETF base stays unchanged. This exposes the interface tension and prevents a funded recommendation. The WACC control is not visible in the screenshots; the user confirmed it was set to 10% for this run.

## Tests and independent challenge

`python3 Capstone/integrated.py` and `--wacc 0.13` produced [base](../Capstone/visible-output.txt) and [stress](../Capstone/stress-output.txt). Raising the assumed WACC from 10% to 13% lowers value from $328.09 to $231.97 and changes the gate from pass/5% to fail/0%. The ETF-only optimizer remains unchanged; the recommendation remains no funded trade. This is an AI-assisted sensitivity, not a locked or AI-off prediction. Earlier CLI integration checks covered candidate cap, failed gate and invalid inputs; they do not validate assumptions, price data, the new web app, or future returns.

AI challenge: Is the 35% GAAP operating margin actually management guidance? Independent review of [Adobe's September 10, 2026 release](https://www.sec.gov/Archives/edgar/data/796343/000079634326000147/adbeex991q326.htm) confirms the $26.576–$26.626 billion FY2026 revenue target and ~22.5% GAAP tax assumption, but states ~45% **non-GAAP** operating margin; it does not state a 35% GAAP margin target. The older Project 1 source record labels 35% as guidance; withdraw that attribution and treat the 35% GAAP margin as an unverified modeling assumption. This weakens the valuation and is one reason for deferral. [Adobe's Q3 10-Q](https://www.sec.gov/Archives/edgar/data/796343/000079634326000156/adbe-20260828.htm) does verify $4,359m cash and $1,280m short-term investments. These checks are partial; the saved share price and all other inputs are not independently verified here. No change to the preserved Project 1 artifact is claimed.

### Actual Purdue GenAI Studio interaction

**Date/model:** 2026-12-09; `gpt-oss:120b`. **Claim:** “Adobe FY2026 GAAP operating margin is 35% as management guidance.” **Status:** `unclear`. **Quoted evidence:** “non-GAAP operating margin of ~45.0%”. **Model reason:** “The excerpt only provides a non-GAAP operating margin estimate and does not state any GAAP operating margin figure, so it neither confirms nor contradicts the 35% GAAP margin claim.” The screenshot shows the human-review checkbox checked. The student identifies this AI-result screenshot as part of the 12% run; the WACC control is not visible. The quote was accepted for the `unclear` status; the output does not establish the 35% claim. The exact generated prompt was not retained.

## Exactly three failure-budget priorities

| Priority | Failure mode | Evidence / uncertainty | Decision impact | Decisive test | Response / owner |
|---|---|---|---|---|---|
| 1 | Gate/overlay masks concentration and mandate risk | No look-through holdings or ADBE return/covariance; direct security not in original universe | Candidate could breach exposure or return rules | Dated holdings, approved mandate, independent return/risk estimates and a fully specified portfolio test | No funding; portfolio owner |
| 2 | Stale or misattributed issuer assumptions | Sep price, GAAP margin attribution withdrawn, high terminal dependence | Gate can reverse | Verify current price and primary filings; challenge WACC, margin and cash flows | Refresh and revalue; issuer analyst |
| 3 | Net feasibility overstated | ETF base 6.34% after assumed cost, below proposed 6.50% net screen; no post-overlay net estimate | Portfolio may miss committee condition | Verify actual costs and forward assumptions; optimize/test net feasibility | Paper-only; portfolio analyst |

## Cold review and limitations

### Partner cold-run verification — CLI command scope

A partner cloned the repository and ran the web app as well as the two documented CLI commands. The partner supplied the Linux/CLI details and output comparisons; the app-specific command, input, elapsed time, first response/error, and exact observed app output were not recorded. On Ubuntu Linux (x86_64), Python 3.12.3 in a new `.venv` with `Capstone/requirements.txt` installed, the CLI commands `python3 Capstone/integrated.py` and `python3 Capstone/integrated.py --wacc 0.13` both exited with code 0 and no errors. Cloning took about one second; each CLI command completed in under one second, excluding dependency installation. A `diff` comparison found the 10% base output identical to `Capstone/visible-output.txt` (27.18% margin of safety, gate PASS, overlay 25% / 5% / 0% / 65% / 5% ADBE) and the 13% stress output identical to `Capstone/stress-output.txt` (Adobe value $231.97, −3.00% margin, gate FAIL, overlay 30% / 5% / 0% / 65% / 0% ADBE). Both CLI outputs end with the README/app action line: “ACTION: no funded trade; paper research only. SYSTEM: REVISE before decision use.” The repository and three unlisted video links were opened without signing in. No separate test-suite run is claimed.

**Additional README-only AI rehearsal (not an independent human run):** Claude's first fresh-clone CLI attempt found a `NameError` in the saved-price print statement; the fix to use `case['price']` is included in this repository. After that correction, Claude used a fresh clone at commit [1a58303](https://github.com/guthrie5-hub/Capstone-Project/commit/1a58303a8b5768b8eb372694f04763bc74defe58) and reran both CLI commands. Both exited 0 and matched the saved base and stress outputs exactly. This automated rehearsal is separate from the partner's reported app/CLI review and is not represented as a human cold run.

The public course architecture specifies that capstone Edition A/B checkpoints and a submitted A-to-B comparison do not apply; my editions are for personal comparison. Corrected text transcripts for all three recorded videos are included in `docs/`. The exact generated prompt was not retained. The supplied 12% screenshots show the lower disposition panel but not the WACC control; the 12% setting is recorded from the student's report. The separate fresh AI-closed 15-minute exercise described in the Week 15 handout is distinct from the locked submission record. Price-data redistribution rights remain uncleared, and the privacy scan was limited; see [source and permissions review](../Capstone/source-permissions-review.md). FRED's BAA series is not used by this integrated calculation and must not be redistributed without checking the applicable terms.

**Student clarification:** The student confirmed that the partner also ran the web app. Do not infer its exact command, settings, elapsed time, first response, or output from the CLI record. The repository is public; price-data redistribution terms remain unresolved.
