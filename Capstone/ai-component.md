# AI component and guardrail status

**Component:** [`genai_component.py`](genai_component.py), called from [`app.py`](app.py). `build_prompt()` prepares the source-bound filing question, `call_genai()` calls Purdue GenAI Studio, and `validate_output()` enforces the JSON fields and exact-quote check. The component asks whether a public filing excerpt supports a GAAP/non-GAAP model assumption, a language task the numeric valuation code cannot perform. A human confirmation is still required before a `supported` result can pass the evidence gate; unclear, contradicted, malformed, or unquoted responses block the direct Adobe paper candidate.

**Access:** [Purdue GenAI Studio chat-completions API](https://docs.rcac.purdue.edu/services/genai/api/) using `GENAI_API_KEY`; the app also supports a manual AI-output route when the API is unavailable. Keys are entered in the page or set locally and must never be committed. The model ID is editable because availability changes; record the returned ID and date for the actual run.

**Validation status:** Component code is in place, but the student's API/manual run, returned model ID, preserved prompt/output, exact-quote guard result, and human source check are pending. Do not claim the required AI component is validated until those are recorded in [validation](validation.md). Codex-assisted development alone did not satisfy the capstone's in-system AI requirement.

Guardrail: AI-generated statements require traceable sources and calculations; model agreement is not independent confirmation. The corrected 35% GAAP margin attribution is an unverified assumption, not company guidance.
