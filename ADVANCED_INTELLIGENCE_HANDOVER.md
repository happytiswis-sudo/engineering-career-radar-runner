## 2026-12-07 — Advanced intelligence architecture milestone

- Paired isolated branch: `feat/advanced-intelligence-kernel-20261207`.
- Private architecture contract: `ADVANCED_INTELLIGENCE_ARCHITECTURE.md` in private source PR #402.
- Baseline inspected: 36 checks in `agent_engine.py`, 18 in `career_intelligence.py`; the existing free score in `deterministic_assessment.py` is weighted configured-skill alias coverage plus conservative qualification and seniority gates. These are deterministic evidence checks, not 54 autonomous reasoners.
- Target architecture: evidence/claim graph, multilingual ontology, BM25/hybrid retrieval, requirement parser, three-valued constraint solver, capability transfer graph, Pareto ranker, career path planner, market intelligence, adversarial verifier and benchmark/calibration loop.
- Acceptance: precision/recall/F1, false-exclusion rate, evidence grounding, contradiction detection, NDCG/MRR, calibration where applicable, runtime and memory. Benchmark must be adjudicated and privacy-safe across English/German; compare with current baseline.
- No private CV, vacancy content/URLs, credentials, history or raw scan output may enter this public runner.
- This milestone is documentation-only. Future runtime changes must be validated at the exact private source SHA by the paired full regression workflow.
- No production scan, workflow dispatch, live provider request, deployment, publication, Supabase/R2 write, HF upload, settings/secrets change or recovery-snapshot mutation. Preserve every verified recovery snapshot.