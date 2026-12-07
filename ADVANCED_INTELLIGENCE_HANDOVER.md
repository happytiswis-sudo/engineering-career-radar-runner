## 2026-12-07 — Advanced intelligence architecture milestone

- Paired isolated branch: `feat/advanced-intelligence-kernel-20261207`.
- Private architecture contract: `ADVANCED_INTELLIGENCE_ARCHITECTURE.md` in private source PR #402.
- Baseline inspected: 36 checks in `agent_engine.py`, 18 in `career_intelligence.py`; the existing free score in `deterministic_assessment.py` is weighted configured-skill alias coverage plus conservative qualification and seniority gates. These are deterministic evidence checks, not 54 autonomous reasoners.
- Target architecture: evidence/claim graph, multilingual ontology, BM25/hybrid retrieval, requirement parser, three-valued constraint solver, capability transfer graph, Pareto ranker, career path planner, market intelligence, adversarial verifier and benchmark/calibration loop.
- Acceptance: precision/recall/F1, false-exclusion rate, evidence grounding, contradiction detection, NDCG/MRR, calibration where applicable, runtime and memory. Benchmark must be adjudicated and privacy-safe across English/German; compare with current baseline.
- No private CV, vacancy content/URLs, credentials, history or raw scan output may enter this public runner.
- This milestone is documentation-only. Future runtime changes must be validated at the exact private source SHA by the paired full regression workflow.
- No production scan, workflow dispatch, live provider request, deployment, publication, Supabase/R2 write, HF upload, settings/secrets change or recovery-snapshot mutation. Preserve every verified recovery snapshot.
- Implementation is now present on the private source branch at exact head `84c2f71057ad37a012e105867fb29d7bb1b248b1`.
- New kernel module: `intelligence_kernel.py`; shared graph, typed provenance, contradiction ledger, requirement ensemble, BM25/RRF hybrid retrieval, transfer graph, three-valued constraint engine, Pareto ranking, adversarial verifier and orchestrator.
- The free deterministic assessment now includes additive `advanced_intelligence` output. Legacy scoring and hard eligibility gates remain unchanged.
- Added focused kernel unit tests and a deterministic-assessment integration test. The runner PR title routes the reusable private regression to the exact same-named private branch; synchronize this runner branch to trigger it.

- Final candidate integration now includes `advanced_intelligence` in the provider-free assessment result; legacy score and hard eligibility gates remain unchanged.
- Additional engines added: risk/cost-weighted Dijkstra career transition planning with explicit prerequisites; Beta-posterior source reliability; vacancy duplicate-candidate and monthly cohort analytics; deterministic UCB1 search allocation.
- Latest private source branch head for paired regression: `3006ec686bc54e92c20180d9c83573bb6cf1ecf9`.

- Regression correction: Pareto fixture now correctly expects candidate C to dominate A; candidate B remains dominated. Prior run #954 exposed this test-fixture expectation error (private suite 816/817 passed; one test assertion failed).
- Current exact private candidate to validate after correction: `549ba892d60357d852a0da29d10f6a4bc590a881`.

- Previous exact candidate `549ba892d60357d852a0da29d10f6a4bc590a881` passed full private regression run #956: 817 Python tests, frontend contracts, role catalogue, extension API/discovery/Arbeitsagentur/schema tests, genuine Chromium dashboard interaction, public retrieval regression and extension package validation/upload all passed.
- Follow-up refinement now under validation: multilingual ontology concept extraction feeds BM25/RRF hybrid retrieval; Pareto ranking keeps unknown objectives unknown rather than assigning a default score.
- New exact private source head requiring paired full regression: `7537dc04431755abaff42bbdef51749c6c6af602`.

- Latest candidate `3caff840d9ae5bd69e474351f68f335a257e09ed` includes the latest safeguards: explicit "not required" modality, zero-score BM25 documents excluded from retrieval rankings, and conservative Pareto dominance requiring complete objective vectors.
- Run #957 validates the prior candidate; this exact new source head must pass a fresh paired full regression before merge.

- Latest source head `4527c0d7ae6810efc42971d1e692c72d4da1d415` corrects the word-boundary escaping in the multilingual "not required" detector. Run #958 was launched against the preceding candidate; validate this exact head before merging.
