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


## Career Radar M2 dependency gate — 2026-12-11

- M3 implementation remains **not started**. The current task is still M2 acceptance, not advanced-intelligence implementation.
- Main repository M2 PR #483 is open/draft. Component implementation PRs #485, #486, #488 and #490 are merged only into the isolated M2 feature branch.
- Final paired regression is runner workflow #48844531797, run against the private candidate via runner PR #456. At the latest verified inspection it is still in progress: private Python, frontend, MCP security/protocol, extension/API/schema and HR acceptance tests have passed; Chromium browser interaction and later workflow cleanup/packaging steps are pending. Full regression must be green before M2 acceptance.
- M2 explicitly excludes Master CV access, CV/evidence intelligence, and application writes. The removal in PR #488 preserves this milestone boundary.
- Do not begin, prototype, deploy or enable M3 until M2 final paired regression succeeds and PR #483 is formally accepted. Preserve the existing private intelligence branches and all verified recovery snapshots; do not overwrite or delete snapshots.
- Cloudflare bot evidence records a feature-branch preview deployment associated with candidate commit `5f33b14c9d01370753a6e7ed91d83685b52451fd`. This is not evidence of production deployment. Production dashboard/Bridge remain separate and untouched.


## M2 exact candidate run status — 2026-12-11

- Current M2 PR #483 head after the documentation-only evidence update: `6d70fb1f0350e08e083963add9e98c04a67bee23`.
- Exact paired regression run #48846493511 is in progress and must log that exact candidate SHA before it can count. Previous green run #48844531797 tested a different SHA and is not acceptance evidence.
- Dashboard workflow #48846493611 was a pull-request validation only; production deployment steps were skipped. M3 remains not started; M2 remains unaccepted.


## M2 exact-candidate gate — current status — 2026-12-11

- Current frozen M2 PR #483 head: `3ea070d3afdb81dbf729cca546a306e5e034d02b`.
- Run #48844531797 is green but invalid for M2 acceptance because it tested a different private candidate SHA.
- Run #48846493511 is an exact-branch-name paired regression attempt; its checkout/ref assertion passed, but it was still running at last inspection and may predate the current frozen head. Inspect its logged candidate SHA after completion.
- If #48846493511 did not test the exact frozen head, rerun the full paired suite against that SHA. M2 remains unaccepted; M3 implementation remains not started.
- Pull-request validation run #48846493611 skipped all Cloudflare production deploy steps; no production deployment occurred.


## M2 exact-head regression attempt 2 — 2026-12-11

- Current M2 candidate PR #483 head: `3ea070d3afdb81dbf729cca546a306e5e034d02b`.
- Rerun of paired workflow #48846493511 is at attempt 2, job `150374862763`. Private checkout and exact revision assertion passed; full Python suite is still running. No final success conclusion yet.
- Attempt 1 was green but tested previous SHA `6d70fb1f0350e08e083963add9e98c04a67bee23`; it cannot authorize M2 acceptance.
- M2 is unaccepted; M3 remains blocked. Require attempt 2 to finish green and verify candidate SHA in logs equals current PR #483 head before merging.


## Career Radar M2 dependency gate update — 2026-12-12

- M2 exact-head paired regression attempt 2, runner workflow #48846493511, completed successfully against private candidate SHA `3ea070d3afdb81dbf729cca546a306e5e034d02b`, exactly matching PR #483 at test time.
- Required functional regression stages passed, including private Python, synthetic retrieval benchmark, frontend contracts, MCP security/protocol, extension/API/schema, Arbeitsagentur, private HR Worker security/encryption, genuine Chromium dashboard interaction and public retrieval regression. The conditional failure-diagnostics step was skipped normally.
- PR #483 remains open/draft while the branch is reconciled with newer main handover-only commits. The reconciled candidate SHA must receive a fresh exact-head full regression before merge.
- M3 implementation remains NOT STARTED and blocked until M2 is accepted. No Master CV/evidence intelligence, application writes, production deployment, live-data activation, or changes to verified recovery snapshots.


## M2 exact candidate revalidation required — 2026-12-12

- Reconciled M2 PR #483 head is `72fa0b7d9a8fea40f9cd60602438a1dd72f0c078`, now based on current main with zero commits behind and mergeable=true.
- The previous green exact-head regression covered `3ea070d3afdb81dbf729cca546a306e5e034d02b`; a fresh paired regression is required for the reconciled SHA.
- Runner workflow #48846493511 attempt 3 has been queued. Confirm its private checkout and exact-revision assertion name `72fa0b7d9a8fea40f9cd60602438a1dd72f0c078`, then require every functional regression step to pass.
- M3 remains NOT STARTED and blocked. No Master CV/evidence intelligence, application writes, production deployment, live-data activation, or recovery snapshot changes.


## M9 MCP hardening — 2026-12-12 (current verification)

- Main source PR #495: https://github.com/happytiswis-sudo/engineering-career-radar/pull/495; branch `fix/m9-mcp-preview-hardening-20261212`; current source head observed during this check: `ca5d38bad06668884531946a291b310ef7045fd4`.
- Runner validation PR #466: https://github.com/happytiswis-sudo/engineering-career-radar-runner/pull/466; branch `test/m9-mcp-hardening-regression-20261212`; head `79c5b5adf9b96604f4807f8c075c9b5814720ee6`.
- Current paired full regression workflow #48974109436 (run #1129), job #150631421714, is **in progress**. Exact private candidate checkout, exact-revision assertion, runner-workspace-only reconciliation/diff checks, focused MCP hardening regression, module compilation, complete private Python suite, synthetic Phase 2 benchmark, private frontend syntax/contracts, MCP security/protocol suite, dashboard role catalogue, extension checks/contracts, Arbeitsagentur tests, extension schema and HR Worker security/encryption tests have completed successfully.
- Pending at last inspection: Chromium installation, genuine Chromium dashboard interactions, public retrieval regression, extension package creation/upload and private checkout cleanup. Workflow conclusion is not available yet; do not merge or accept M9 until all required steps/jobs are completed and successful.
- Earlier run #48973542381 did test exact source SHA `e749ff19ede8cbac74e627ceaa0d5cc3ecfbc1cf` and passed the complete regression as recorded in its job evidence, but it does **not** validate the newer current source head `ca5d38bad06668884531946a291b310ef7045fd4`.
- Runner PR validation workflow #48974109416 succeeded; public runner smoke workflow #48974109500 succeeded; dashboard deployment workflow #48974109522 succeeded while its dashboard Worker, Bridge and post-deployment verification steps were skipped. Those are validation outcomes, not authorization to deploy.
- Main PR #495 and runner PR #466 remain open, draft and unmerged. No production deployment, preview deployment, secrets/configuration mutation, Access subject configuration, rate-limit namespace creation, Bridge binding, endpoint call, scanner/report execution, production data write, R2 operation, or recovery snapshot mutation/deletion occurred. Preserve every verified recovery snapshot. Production remains NO-GO.
- Main repository tree contains no file matching `*handover*`; M9 handover notes are currently present in the MCP README and PR record. Do not assume or write a main-repository handover path without locating/creating a deliberate reviewed handover artifact on a dedicated branch.
