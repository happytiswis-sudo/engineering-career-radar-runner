## 2026-12-07 — Advanced intelligence architecture milestone

- Private architecture contract: `ADVANCED_INTELLIGENCE_ARCHITECTURE.md` in private source PR #402.
- Current working paired runner branch: `feat/advanced-intelligence-kernel-20261207`; PR #355 contains the public-safe handover (`ADVANCED_INTELLIGENCE_HANDOVER.md`).
- Baseline inspected: 36 checks in `agent_engine.py`, 18 in `career_intelligence.py`; the free assessment in `deterministic_assessment.py` is weighted configured-skill alias coverage plus conservative qualification and seniority gates. These are narrow evidence checks, not 54 autonomous reasoning agents.
- Target architecture: evidence/claim graph, multilingual ontology, BM25/hybrid retrieval, requirement parser, three-valued constraint solver, capability transfer graph, Pareto ranker, career path planner, market intelligence, adversarial verifier and benchmark/calibration loop.
- Paired runner PR #355 validation: public smoke #1661 passed. Runner workflow validation #952 is executing the full private Python/frontend/extension/Chromium/retrieval regression against the current private `main`; it is not yet a completed pass.
- No private CV, vacancy content/URLs, credentials, history or raw scan output may enter this public runner.
- No production scan, workflow dispatch, live provider request, deployment, publication, Supabase/R2 write, HF upload, settings/secrets change or recovery-snapshot mutation. Preserve every verified recovery snapshot.