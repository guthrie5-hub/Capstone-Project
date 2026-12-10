# Evidence, interface and validation — current integrated version

The earlier projects are preserved; [integrated.py](../Capstone/integrated.py) and [app.py](../Capstone/app.py) are the capstone repair. The valuation gate feeds a 5%-maximum VTI-funded **paper candidate** into the portfolio display. It does not estimate a direct-stock return or covariance, reoptimize the portfolio, or establish net mandate compliance.

## Locked Changed-Input Record — prediction only

**Status:** The student prediction is committed to GitHub before the 12% WACC app run. Do not run the changed-input scenario until ready to capture and compare the result.

**Changed input:** Adobe WACC, from 10% to 12%.

**AI-off prediction, verbatim:** “I changed WACC from 10% to 12%. Before running the app, I predict Adobe value will decrease; the valuation gate and ADBE paper weight will decrease; the ETF-only mix will increase; and the committee action will sell. I expect this because WACC decreases the value as it increases.”

**Immutable pre-run snapshot commit:** [c067926](https://github.com/guthrie5-hub/Capstone-Project/commit/c067926c3f283eb653288538541973518b409a88).

**Actual 12% output (from the screenshot supplied in chat):** Adobe value $257.25/share; saved close $238.93/share; valuation margin 7.12% versus the assumed 20% gate; ETF-only base return 6.54%; ETF-only weights VTI/VXUS/BND/SGOV = 30%/5%/0%/65%; estimated annual volatility 5.47%; illustrative net after assumed 0.20 percentage-point cost = 6.34%. The screenshot shows the Historical model outputs section only; it does not show the lower portfolio/system disposition panel.

**Prediction comparison:** Adobe value decreases from the 10% baseline of $328.09 to $257.25 — matched. The margin falls from 27.18% to 7.12%, below the assumed 20% gate — gate prediction matched. Because the gate fails, the app's calculation sets the direct ADBE paper weight to 0%; this follows the displayed gate and current code, though the paper-weight panel is not visible in the supplied screenshot. The ETF-only mix remains 30%/5%/0%/65%, so the prediction that it would increase did not match. The committee action is not “sell”: the app's configured action remains defer funded investment, permit zero-capital research, and revise before decision use; there is no existing funded ADBE position or sell-order output. The supplied screenshot does not show that lower action panel.

**Explanation / decision effect:** Increasing WACC from 10% to 12% lowers the discounted issuer value and margin of safety, so the direct-stock gate closes. The ETF optimizer does not use WACC, so its ETF-only weights stay unchanged. The scenario removes the ADBE paper candidate but does not authorize selling or change the no-funded-investment recommendation. Save a full-screen capture including the lower disposition panel when available.

## Evidence graph

| Claim / use | Component | Source / as-of | Convention / output | Test / result | Owner (proposed) | Reversal trigger |
|---|---|---|---|---|---|---|
| Adobe value supports a paper screen only | [FCFF](../Project%201/adobe_project1.py) | [Source record](../Project%201/adobe_project1_sources.md); Q3 statements Aug 28, 2026; saved close Sep 24 | USD millions / million shares → USD/share; $328.09 base, $238.93 price, 10% assumed WACC | Rerun; $288.49 at 11% matches prior [output](../Project%201/visible_output.md); 13% stress $231.97 | Issuer analyst | Refreshed price, cash flows or assumptions fail gate |
| Candidate is 5% and transfers from VTI | [integrated.py](../Capstone/integrated.py) | DCF output and saved price; project rules | (value − price)/value = 27.18%; threshold 20%, position cap 5%; overlay 25/5/0/65/5 | 13% WACC → −3.00% margin and 0% direct ADBE; prior gate and invalid-input checks recorded | Integration owner | Gate fails or candidate cap/universe not approved |
| ETF-only base passes gross objective | [portfolio.py](../Project%202/portfolio.py) | [Historical price input](../Project%202/prices.csv), adjusted monthly prices Oct 2021–Sep 2026, downloaded Oct 22 | Monthly arithmetic mean × 12; 30/5/0/65%, 6.54% gross, 5.47% volatility, 65% SGOV | Reproduced; prior three legacy checks recorded | Portfolio analyst | Data, mandate or assumptions change |
| Cost stress falls short of proposed net screen | Cost display | Same base; 0.20 percentage point is an assumption | 6.54% − 0.20% = 6.34%, below proposed 6.50% net condition; original objective was gross | Arithmetic check; no cost optimization | Portfolio analyst | Verified costs and defensible net assumptions support a different result |
| Filing-language evidence gate | [GenAI component](../genai_component.py) in [web app](../Capstone/app.py) | SEC excerpt supplied at run time; Purdue GenAI Studio API | Classify whether excerpt supports the model's stated GAAP/non-GAAP assumption; exact-quote and status guard; human confirmation | API returned `unclear` with `gpt-oss:120b` on 2026-12-09; empty quote accepted for `unclear`; human-review box checked. Exact prompt capture remains pending. | Analyst / human reviewer | Invalid or unclear output blocks the paper candidate; supported output still cannot establish portfolio compliance |
| Defer funding and revise | Committee judgment | Above and unresolved overlay inputs | Paper only; no claim of overlay return or net feasibility | Gate stress and source checks; independent review pending | Committee / independent reviewer | Reassess with current data, mandate, full exposures, costs and independent validation |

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

**Test setup:** At the requested 10% WACC base case, the Adobe valuation clears its assumed 20% gate (historical margin 27.18%), while the investment component's base universe remains VTI/VXUS/BND/SGOV and direct ADBE is an unapproved exception. The GenAI filing check returned `unclear` for the 35% GAAP-margin-as-guidance claim.

**Observed disposition:** The paired app screenshots show an ETF-only mix of 30%/5%/0%/65%, an evidence-gated paper display of 30%/5%/0%/65%/0%, and committee action to defer funded investment, permit zero-capital research, and revise before decision use. Thus the issuer screen alone does not add ADBE to the portfolio; the unclear evidence result blocks the direct candidate, while the ETF base stays unchanged. This exposes the interface tension and prevents a funded recommendation. The WACC control is not visible in the screenshots; the user confirmed that it was set to 10% for this run.

## Tests and independent challenge

`python3 Capstone/integrated.py` and `--wacc 0.13` produced [base](../Capstone/visible-output.txt) and [stress](../Capstone/stress-output.txt). Raising the assumed WACC from 10% to 13% lowers value from $328.09 to $231.97 and changes the gate from pass/5% to fail/0%. The ETF-only optimizer remains unchanged; the recommendation remains no funded trade. This is an AI-assisted sensitivity, not a locked or AI-off prediction. Earlier CLI integration checks covered candidate cap, failed gate and invalid inputs; they do not validate assumptions, price data, the new web app, or future returns.

AI challenge: Is the 35% GAAP operating margin actually management guidance? Independent review of [Adobe's September 10, 2026 release](https://www.sec.gov/Archives/edgar/data/796343/000079634326000147/adbeex991q326.htm) confirms the $26.576–$26.626 billion FY2026 revenue target and ~22.5% GAAP tax assumption, but states ~45% **non-GAAP** operating margin; it does not state a 35% GAAP margin target. The older Project 1 source record labels 35% as guidance; withdraw that attribution and treat the 35% GAAP margin as an unverified modeling assumption. This weakens the valuation and is one reason for deferral. [Adobe's Q3 10-Q](https://www.sec.gov/Archives/edgar/data/796343/000079634326000156/adbe-20260828.htm) does verify $4,359m cash and $1,280m short-term investments. These checks are partial; the saved share price and all other inputs are not independently verified here. No change to the preserved Project 1 artifact is claimed.

### Actual Purdue GenAI Studio interaction

**Date:** 2026-12-09 (screenshot supplied in chat; time not displayed). **Route/model:** Purdue GenAI Studio API, `gpt-oss:120b`. **Claim:** “Adobe FY2026 GAAP operating margin is 35% as management guidance.” **Output:** `unclear`; quote is empty; reason: “The excerpt mentions only non-GAAP operating margin (~45%) and GAAP tax rate, but provides no GAAP operating margin figure to support or contradict the 35% claim.” The app displayed the output and the human-review checkbox was checked; this indicates the response passed the app's schema/quote validation. An empty quote is allowed for `unclear`.

**Challenge/correction:** The output was checked against the cited release. Its `unclear` classification is appropriate: the release states a ~45% non-GAAP margin, but does not give a 35% GAAP margin or establish that such a target is impossible. Correct the prior guidance attribution by treating 35% as an unverified modeling assumption, not management guidance. This distinction prevents the model from overstating what the excerpt proves. The exact generated prompt was not visible in the supplied screenshot; it remains available from the app's **Exact prompt sent to the model** expander if needed for the record.

## Exactly three failure-budget priorities

| Priority | Failure mode | Evidence / uncertainty | Decision impact | Decisive test | Response / owner |
|---|---|---|---|---|---|
| 1 | Gate/overlay masks concentration and mandate risk | No look-through holdings or ADBE return/covariance; direct security not in original universe | Candidate could breach exposure or return rules | Dated holdings, approved mandate, independent return/risk estimates and a fully specified portfolio test | No funding; portfolio owner |
| 2 | Stale or misattributed issuer assumptions | Sep price, GAAP margin attribution withdrawn, high terminal dependence | Gate can reverse | Verify current price and primary filings; challenge WACC, margin and cash flows | Refresh and revalue; issuer analyst |
| 3 | Net feasibility overstated | ETF base 6.34% after assumed cost, below proposed 6.50% net screen; no post-overlay net estimate | Portfolio may miss committee condition | Verify actual costs and forward assumptions; optimize/test net feasibility | Paper-only; portfolio analyst |

## Cold review and limitations

**Independent README run — initial attempt (2026-12-10; failure found):** A partner cloned this private repository on Ubuntu Linux (x86_64), Python 3.12.3. From the repository root they created and activated `.venv`, installed `Capstone/requirements.txt`, and launched the app with `python -m streamlit run Capstone/app.py --server.headless true` because the computer had no browser. Setup and app launch had no errors. The local URL appeared about one second after launch; the app rendered through Streamlit's test runner. With no API key, the UI clearly directed the reviewer to add a key or use the manual route, and kept the ADBE candidate blocked. Time to a working app was about 26 seconds after clone. At 10% WACC, the app showed Adobe value $328.09/share, saved close $238.93/share, 27.18% margin, 6.54% ETF base return, 30%/5%/0%/65% ETF weights, and committee action to defer funded investment, allow zero-capital research, and revise before decision use; the README and app decision agreed.

The README's two CLI commands, `python3 Capstone/integrated.py` and `python3 Capstone/integrated.py --wacc 0.13`, both failed at line 56 with `NameError: name 'adobe' is not defined`; neither produced a result. The reviewer traced this to `main()` referencing `adobe.MARKET_PRICE`, although `adobe` is local to `calculate_case()`. The reviewer tested a scratch-only correction to `case['price']`; both commands then reproduced the saved 10% and 13% output files exactly. That scratch result is reviewer evidence, not a run of the corrected repository.

**Correction:** The repository's `Capstone/integrated.py` now prints the returned `case['price']` value (commit [40de8db](https://github.com/guthrie5-hub/Capstone-Project/commit/40de8db71c5d89b164b96664a3d6cbbb9c8dc79a)). The app's missing-key message was also adjusted to avoid duplicate punctuation (commit [272f0d3](https://github.com/guthrie5-hub/Capstone-Project/commit/272f0d300b3ee8eca3e121bec6b835df9862b364)). The independent run has **not yet passed after this correction**. Ask the reviewer to pull or freshly clone the latest main branch and rerun the README commands; record those results separately.

The public course architecture specifies that capstone Edition A/B checkpoints and a submitted A-to-B comparison do not apply; the student's own editions are for personal comparison. The locked human-authored AI-off prediction, actual GenAI component run/validation, three capstone recordings, course-team repository access check and submission receipt remain outstanding. The separate fresh AI-closed 15-minute exercise is described in the Week 15 handout and is distinct from the locked submission record. Data licensing and private information require final human review; see [source and permissions review](../Capstone/source-permissions-review.md). FRED's BAA series is not used by this integrated calculation and must not be redistributed without checking the applicable terms.

**Repaired-version automated rehearsal:** A temporary copy of `Capstone`, `Project 1` and `Project 2` ran all five README commands using Python 3.13.16 on the local machine; all returned zero, the base and stress text exactly matched their saved output, and both three-test suites passed. Total command time was 0.281 seconds, excluding copying and reading. This is not an independent human cold run, a fresh dependency installation, or a logged-out repository check. The scripts also parsed under Python 3.10 grammar, but were not executed on Python 3.10.
