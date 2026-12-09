AI announcement: Codex assisted with development, analysis, testing and drafting; the analysis and decision are mine. Education, not investment advice.

# Capstone — valuation gate and portfolio research

**Decision:** The seven-year portfolio committee should defer funded investment, allow a zero-capital research pilot, and require the system to be revised before decision use. The historical exercise suggests a possible 5% direct ADBE paper candidate, not a trade. The ETF-only base fails the committee's illustrative net-of-cost screen, and the revised portfolio's return and risk are unknown.

**Architecture:** Adobe FCFF value and the saved ADBE price feed a margin-of-safety gate. If the gap reaches an assumed 20%, an assumed maximum 5% direct paper position replaces the same amount of VTI in the Project 2 ETF-only base. If it fails, no direct ADBE position is proposed. The app also checks whether a supplied public filing excerpt supports the model's GAAP/non-GAAP assumption using Purdue GenAI Studio, with a JSON/quote guard and required human review; the evidence check can block the paper candidate. The gate and cap are judgmental assumptions, not evidence that the overlay meets the mandate. VTI may already own Adobe; look-through concentration is unknown. The API call has not yet been run with the student's credentials; until then the AI component is implemented but not validated. See [AI component](Capstone/ai-component.md).

## Run

Requires Python 3.10 or newer. From the repository root, install the app dependencies and start the web app:

```sh
python3 -m pip install -r Capstone/requirements.txt
streamlit run Capstone/app.py
```

The app offers a Purdue GenAI Studio API route. Create a local key in the app or set `GENAI_API_KEY` in the shell; never commit a real key. If the API is unavailable, use the manual-output route and preserve the exact prompt, output, and guard/human-validation result in the validation record. The API model ID is editable and must be recorded as returned. The repository includes this app folder alongside `Project 1` and `Project 2`.

The command-line reports remain available from the repository root:

```sh
python3 Capstone/integrated.py
python3 Capstone/integrated.py --wacc 0.13
```

Compare the base and stress results with [visible output](Capstone/visible-output.txt) and [stress output](Capstone/stress-output.txt). The WACC case is an AI-assisted sensitivity, not the required human-authored locked prediction. The command-line runner needs no network; the web app's GenAI route requires a Purdue API key, with a documented manual alternative. File dates and assumptions describe a historical research snapshot; the runner does not refresh prices. `run.py` and `connected_test.py` retain earlier demonstrations.

In the web app, the finance result appears under **Historical model outputs** and **Portfolio and system disposition**; the command-line snapshots are saved separately in the two output files above.

## Main files

- `app.py` — Streamlit user interface and two-part committee disposition.
- `integrated.py` — deterministic DCF-to-ETF paper-screen calculation.
- `genai_component.py` — Purdue GenAI Studio client and output/quote guard.
- `docs/decision-memo.md`, `docs/validation-and-ai-use.md`, and `docs/launch-post.md` — canonical written submission drafts.
- `visible-output.txt` and `stress-output.txt` — saved historical command-line outputs.

Read the canonical [committee memo](docs/decision-memo.md), [validation and evidence](docs/validation-and-ai-use.md), and [submission manifest](manifest.md). The root-level `memo.md` and `validation.md` are working-source copies. The current integration is a capstone repair; the original Project 1 and Project 2 files remain unchanged. Earlier milestone and rubric notes are historical working evidence, not part of this submission.

For the work that still requires the student or an independent reviewer, see [your next steps](Capstone/your-next-steps.md).
