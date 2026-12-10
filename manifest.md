# Capstone submission manifest

**Repository:** [Capstone-Project](https://github.com/guthrie5-hub/Capstone-Project) (`main`). The repository and all three unlisted video links were opened without signing in. Brightspace submission of the memo and validation record is separate from this GitHub push.

## Project files

| Deliverable | Repository location | Notes |
|---|---|---|
| Instructions and dependencies | [README](https://github.com/guthrie5-hub/Capstone-Project/blob/main/README.md) · [requirements](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/requirements.txt) · [.env.example](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/.env.example) | Python install, Streamlit launch, CLI commands, and key handling. `.env.example` contains no key. |
| Application and calculation | [Streamlit app](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/app.py) · [integrated runner](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/integrated.py) · [GenAI component](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/genai_component.py) | App, deterministic valuation/portfolio integration, and filing-language check. |
| Issuer model and source record | [Adobe model](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Project%201/adobe_project1.py) · [Adobe source notes](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Project%201/adobe_project1_sources.md) | Reused project components. |
| Portfolio model and historical input | [Portfolio engine](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Project%202/portfolio.py) · [monthly price data](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Project%202/prices.csv) | Historical research input through Sep. 2026. Yahoo data redistribution terms have not been cleared; see [source and permissions review](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/source-permissions-review.md). |
| Saved command-line outputs | [10% base](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/visible-output.txt) · [13% stress](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/stress-output.txt) | Both reproduced by the documented commands; see validation record. |
| Locked 12% changed-input result | [Observed result](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/wacc-12-observed-output.txt) · [pre-run prediction commit](https://github.com/guthrie5-hub/Capstone-Project/commit/c067926c3f283eb653288538541973518b409a88) | Screenshots show the AI response and lower disposition panel. The 12% setting is user-reported because the WACC control is outside the screenshots. |
| Decision memo | [Committee memo](https://github.com/guthrie5-hub/Capstone-Project/blob/main/docs/decision-memo.md) | Recommendation, evidence, limitations, conditions, and committee ask. |
| Validation and AI-use record | [Validation record](https://github.com/guthrie5-hub/Capstone-Project/blob/main/docs/validation-and-ai-use.md) | Locked prediction, observed sensitivity, AI result, source challenge, partner cold-run details, and limitations. Exact generated prompt was not retained. |
| AI component note | [AI component and guardrail status](https://github.com/guthrie5-hub/Capstone-Project/blob/main/Capstone/ai-component.md) | Documents purpose, model access, guard, and human review. |
| Video 1 — **Capstone Video 1** | [YouTube](https://www.youtube.com/watch?v=OlFWm7yCZqI) · [corrected text transcript](https://github.com/guthrie5-hub/Capstone-Project/blob/main/docs/transcript-video-1.txt) | 3:13; link opens logged out. Player reports captions unavailable. Index: 0:01 disclosure; 0:21 recommendation and scope; 0:44 source correction and AI check; 1:49 locked changed-input result; 2:49 conclusion and limits. |
| Video 2 — **Capstone Video 2** | [YouTube](https://www.youtube.com/watch?v=ovQTwfxjGD4) · [corrected text transcript](https://github.com/guthrie5-hub/Capstone-Project/blob/main/docs/transcript-video-2.txt) | 4:10; link opens logged out. Player reports captions unavailable. Index: 0:02 disclosure; 0:21 architecture; 0:39 valuation gate; 1:04 portfolio results; 1:52 AI evidence gate; 2:30 12% sensitivity; 3:14 partner reproducibility; 3:54 limitations. |
| Video 3 — **Capstone Video 3** | [YouTube](https://www.youtube.com/watch?v=pWNoOi4Xz-w) · [corrected text transcript](https://github.com/guthrie5-hub/Capstone-Project/blob/main/docs/transcript-video-3.txt) | 3:28; link opens logged out; player reports captions unavailable. The opening frame shows Slide 12 of 13 in the slide deck, not the live app required by the assignment. Index: 0:00 disclosure; 0:29 committee action; 0:48 ETF results; 1:26 valuation screen; 1:51 evidence check; 2:32 13% stress and 12% sensitivity; 3:03 conditions and ask. |
| Optional project summary | [Launch post](https://github.com/guthrie5-hub/Capstone-Project/blob/main/docs/launch-post.md) | About 800 words; not a separate publication. |

## Submission-readiness items

The repository files are committed, but these video requirements are not yet verified as complete:

- [ ] Add/enable corrected captions for Videos 1–3. Each logged-out player currently reports captions unavailable. The text transcript files are in the repository, but the assignment also asks for YouTube transcripts/captions enabled.
- [ ] Re-record or replace Video 3 so it opens with the live app running. Its current opening frame shows a browser displaying Slide 12 of 13.

## Frozen-file checklist

The final repository snapshot includes:

- [x] README, dependency list, and empty-key example.
- [x] Streamlit app, integrated runner, GenAI component, and reused issuer/portfolio source files with their required historical input.
- [x] Saved 10% and 13% outputs and the documented 12% changed-input result.
- [x] Decision memo and validation/AI-use record in Markdown.
- [x] Three YouTube links and matching text transcripts.
- [x] This manifest, including video duration, timestamp index, and logged-out access result.
- [x] No temporary slide deck or obsolete recording/next-step drafts.

## Reproducibility and access

A partner reports cloning the public repository, running the web app, and running both CLI commands on Ubuntu Linux (x86_64), Python 3.12.3, in a new `.venv` with `Capstone/requirements.txt` installed. The CLI commands exited successfully and matched the saved 10% and 13% outputs byte-for-byte. The partner's exact app command, settings, elapsed time, first response/error, and observed app output were not recorded. My documented CLI reruns also match both saved outputs. No separate test suite is claimed.

The repository is public. The three unlisted YouTube links loaded in a logged-out session. The supplied 12% screenshots do not show the WACC control; the 12% value in the record is based on the student's identification of that run. The price-data reuse terms remain unresolved, as described in the source review.
