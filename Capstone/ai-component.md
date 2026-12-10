# AI component and guardrail status

**Component:** [`genai_component.py`](genai_component.py), called from [`app.py`](app.py). `build_prompt()` prepares the source-bound filing question, `call_genai()` calls Purdue GenAI Studio, and `validate_output()` enforces the JSON fields and exact-quote check. The component asks whether a public filing excerpt supports a GAAP/non-GAAP model assumption, a language task the numeric valuation code cannot perform. A human confirmation is still required before a `supported` result can pass the evidence gate; unclear, contradicted, malformed, or unquoted responses block the direct Adobe paper candidate.

**Access:** [Purdue GenAI Studio chat-completions API](https://docs.rcac.purdue.edu/services/genai/api/) using `GENAI_API_KEY`; the app also supports a manual AI-output route when the API is unavailable. Keys are entered in the page or set locally and must never be committed. The model ID is editable because availability changes; record the returned ID and date for the actual run.

**Validation status:** The documented December 9, 2026 API run used `gpt-oss:120b`, returned `unclear`, and passed the status guard; the human-review box was checked and the source was examined. The exact generated prompt was not retained; the claim, excerpt, response, and human-review result are recorded in the [validation record](../docs/validation-and-ai-use.md). Codex-assisted development alone does not satisfy the in-system AI requirement.

Guardrail: AI-generated statements require traceable sources and calculations; model agreement is not independent confirmation. The corrected 35% GAAP margin attribution is an unverified assumption, not company guidance.
