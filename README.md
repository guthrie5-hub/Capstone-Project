AI announcement: Codex assisted with development, analysis, testing and drafting; the analysis and decision are mine. Education, not investment advice.

# Capstone — valuation gate and portfolio research

**Decision:** The seven-year portfolio committee should defer funded investment, allow a zero-capital research pilot, and require the system to be revised before decision use. The historical exercise suggests a possible 5% direct ADBE paper candidate, not a trade. The ETF-only base fails the committee's illustrative net-of-cost screen, and the revised portfolio's return and risk are unknown.

**Architecture:** Adobe FCFF value and the saved ADBE price feed a margin-of-safety gate. If the gap reaches an assumed 20%, an assumed maximum 5% direct paper position replaces the same amount of VTI in the Project 2 ETF-only base. If it fails, no direct ADBE position is proposed. The app also checks whether a supplied public filing excerpt supports the model's GAAP/non-GAAP assumption using Purdue GenAI Studio, with a JSON/quote guard and required human review; the evidence check can block the paper candidate. The gate and cap are judgmental assumptions, not evidence that the overlay meets the mandate. VTI may already own Adobe; look-through concentration is unknown. The API returned `unclear` using `gpt-oss:120b` on 2026-12-09; paired screenshots show the evidence-gated 0% ADBE display and committee disposition. The user confirmed WACC was set to 10% for those screenshots; the exact prompt can be copied from the app expander if needed. See [AI component](Capstone/ai-component.md).

## Run

Requires Python 3.10 or newer. From the repository root, create and activate a virtual environment, then install the app dependencies and start the web app. This avoids system-Python restrictions such as PEP 668 on recent Linux distributions.

macOS or Linux:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r Capstone/requirements.txt
python -m streamlit run Capstone/app.py
```

Windows PowerShell: replace the activation command above with `.venv\\Scripts\\Activate.ps1`.

The app offers a Purdue GenAI Studio API route. Create a local key in the app or set `GENAI_API_KEY` in the shell; never commit a real key. If the API is unavailable, use the manual-output route and preserve the exact prompt, output, and guard/human-validation result in the validation record. The API model ID is editable and must be recorded as returned. The repository includes this app folder alongside `Project 1` and `Project 2`.

The command-line reports remain available from the repository root:

```sh
python3 Capstone/integrated.py
python3 Capstone/integrated.py --wacc 0.13
```

Compare the 10% base and 13% stress results with [visible output](Capstone/visible-output.txt) and [stress output](Capstone/stress-output.txt). The human-authored, pre-committed [12% changed-input result](Capstone/wacc-12-observed-output.txt) is recorded separately in the validation document. The command-line runner needs no network; the web app's GenAI route requires a Purdue API key, with a documented manual alternative. File dates and assumptions describe a historical research snapshot; the runner does not refresh prices. `Capstone/run.py` retains the earlier command-line interface.

In the web app, the finance result appears under **Historical model outputs** and **Portfolio and system disposition**; the command-line snapshots are saved separately in the two output files above.

## Main files

- `app.py` — Streamlit user interface and two-part committee disposition.
- `integrated.py` — deterministic DCF-to-ETF paper-screen calculation.
- `genai_component.py` — Purdue GenAI Studio client and output/quote guard.
- `docs/decision-memo.md`, `docs/validation-and-ai-use.md`, and `docs/launch-post.md` — canonical written submission drafts.
- `visible-output.txt` and `stress-output.txt` — saved historical command-line outputs.

Read the canonical [committee memo](docs/decision-memo.md), [validation and evidence](docs/validation-and-ai-use.md), and [submission manifest](manifest.md). The current integration reuses the Adobe model and ETF optimizer from Project 1 and Project 2; only the files required to run and document the capstone are included here.

For the work that still requires the student or an independent reviewer, see [your next steps](Capstone/your-next-steps.md).
