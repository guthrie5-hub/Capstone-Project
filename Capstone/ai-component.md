# AI component and guardrail status

**Component:** [`genai_component.py`](genai_component.py), called from [`app.py`](app.py). It asks Purdue GenAI Studio to interpret whether a public filing excerpt supports a GAAP/non-GAAP model assumption, a language task the numeric valuation code cannot perform. The app only accepts an allowlisted status and requires an exact quote from the supplied excerpt; a human confirmation is still required before a `supported` status can pass the evidence gate. Unclear, contradicted, malformed, or unquoted responses block the direct Adobe paper candidate.

**Access:** [Purdue GenAI Studio chat-completions API](https://docs.rcac.purdue.edu/services/genai/api/) using `GENAI_API_KEY`; the app also supports a manual AI-output route when the API is unavailable. Keys are entered in the page or set locally and must never be committed. The model ID is editable because availability changes; record the returned ID and date for the actual run.

**Validation status:** Component code is in place, but the student's API/manual run, returned model ID, preserved prompt/output, exact-quote guard result, and human source check are pending. Do not claim the required AI component is validated until those are recorded in [validation](validation.md). Codex-assisted development alone did not satisfy the capstone's in-system AI requirement.

Guardrail: AI-generated statements require traceable sources and calculations; model agreement is not independent confirmation. The corrected 35% GAAP margin attribution is an unverified assumption, not company guidance. The [correlated-evidence challenge](shared-evidence-challenge.md) remains a hypothetical reasoning test, not evidence of an adversarial model run.
