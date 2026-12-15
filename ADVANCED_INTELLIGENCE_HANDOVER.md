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


## M3-P2 Bridge adversarial follow-up — 2026-12-13

- Paired source handover was updated after preflight review: `engineering-career-radar/AI_HANDOFF.md` blob `1104b5026d55f845f9eb8eecd0dcb33e07259ac5` (commit `1f5da24550aecd0e9cdd652fe1079e5781d80451`). Read that source note first; it supersedes older statements here that M3 was not started.
- PR #520 remains OPEN / DRAFT / UNMERGED at exact reviewed head `662ea4a9309fb7dd3d4bdffd1e99100bda2c7fb8`. M3-P2 PR #523 is OPEN / DRAFT / UNMERGED and stacked directly on it. Branch `test/m3-bridge-adversarial-completion-20261213`, latest head `237771af3061a82785313f2bfc6a51a2b1da2881`.
- Added actual Bridge Worker method gating plus adversarial tests for dashboard-key ordering/body-read prevention, malformed timestamp/UUID/signature, invalid UTF-8 and body shapes, raw Content-Length header preservation and malformed declarations, malformed upstream response shapes, and exact 300,000/300,001-byte response bounds. Added SQL field allowlisting for vacancy output; private/CV/internal synthetic fields and arbitrary `source_fields` blobs are excluded at the provider boundary.
- PostgreSQL 17 integration job passed on the prior run checkout `1b07be73ec9d0fcd76f90e93ff144f899fdb33c8`, including the owner/replay migration, ACL, cross-connection atomic single-winner, duplicate active claim, and expiry/reclaim. However, that run's Node suite failed on harness/body-consumption and old response-size fixture issues. Corrections were committed and read back in the branch tree at current head `237771af3061a82785313f2bfc6a51a2b1da2881`; the GitHub rerun path still binds to older SHA `1b07be7...`. **Do not claim exact-current-head full M3 CI green** until fresh Node and PostgreSQL checks bind to `237771a...`.
- Local test sandbox attempt was unavailable (HTTP 402), and no hosted substitute was used. No Supabase or Cloudflare account/data/secrets, deployed Worker/preview, production, staging, or deployment was accessed. PR #520 conversation has a Cloudflare automated preview-deployment notification for `662ea4a...`; treat it as a reported preview event only, not production validation. Preserve the distinction.
- No recovery snapshots changed. No merge. Keep both PRs draft/unmerged and M3 **NOT ACCEPTED**. Next: obtain current-head M3 Node + PostgreSQL exact-sha evidence; review SQL projection and confirm no protected fields can be nested in the returned allowlisted columns; only then update acceptance assessment.


## M3-P3 exact-head recovery and vacancy data boundary — 2026-12-13

- Paired source handover has been updated: `engineering-career-radar/AI_HANDOFF.md` blob `761969e92b71efcfd5cc69d037c9e9acc3b1c6a5` (commit `736ef8671c43eae7c035ff1b549873a670cb4ea5`). Read it first; this P3 note supersedes older P2 entries below that said current-head CI was outstanding.
- PR #523 exact head `237771af3061a82785313f2bfc6a51a2b1da2881` had a corrupted Git tree: compare against reviewed #520 base `662ea4a9309fb7dd3d4bdffd1e99100bda2c7fb8` showed 299 unexpected removals and one modified file. PR #523 remains open/draft/unmerged and a warning comment `7669473833` says not to merge it as-is.
- Safe recovery/validation PR #524 is open/draft/unmerged on `fix/m3-p3-restore-tree-and-security-verify-20261213`. Its parent is exact #523 head, while its full tree was restored from reviewed #520 base plus intended P2 test and focused P3 changes. Diff against reviewed base is seven intended files, zero removals. Latest SHA: `8e2eadc58fa1bea8f6fa72db374f8b49e8da734b`.
- P3 closed a real vacancy data-boundary defect: original SQL returned raw `job_data`, and MCP worker copied `source_fields` and arbitrary object/array values. New follow-up migration `20261213130000_m3_vacancy_field_allowlist.sql` allows only named scalar public fields and string-only arrays; nested objects, source_fields, private/internal notes, and object array members are excluded. MCP worker applies the same projection.
- Added hostile nested/private fixtures and assertions in the isolated PostgreSQL 17 and Node runtime tests. Added POST-only route method guard before body consumption, lazy body/auth ordering test harness, and raw Content-Length preservation.
- Exact-head GitHub Actions run `49090696800` on `8e2eadc58fa1bea8f6fa72db374f8b49e8da734b` completed SUCCESS: private-runtime-contract PASS (Python compile, adapter, runtime/engine smoke, Bridge owner/replay contract, MCP Worker 47/47, syntax); postgres-owner-replay PASS (PostgreSQL 17, 4/4 tests including atomic concurrent single-winner replay, expiry/reclaim, ACL/owner binding, nested field allowlist).
- All validation used GitHub Actions' disposable PostgreSQL 17 service and local mocks. No hosted Supabase or Cloudflare accounts, secrets, Worker/preview, production, staging, or deployment were accessed. No production migration executed; no recovery snapshots modified.
- PR #520 open/draft/unmerged; PR #523 open/draft/unmerged and blocked from merge; PR #524 open/draft/unmerged. No merge. M3 remains **NOT ACCEPTED** pending independent review of the repaired tree, field projection and security evidence.


## M3-P4 independent security review — 2026-12-13

- Paired private source handover updated at blob `389378237a065c70e2b11d5216636623a96a8879` (commit `78d88e0f095eeb6a5273198e3744753801fc6656`). Read that source note first; it is authoritative for P4.
- Independent review found the actual Bridge `POST /m3/vacancy` route verified HMAC/timestamp/request schema but did not atomically claim the signed request UUID before its vacancy RPC. The separate replay endpoint and SQL concurrency test were not enough to protect the vacancy route itself.
- Dedicated private source branch: `fix/m3-p4-bridge-vacancy-replay-acceptance-20261213`, based on exact PR #524 head `8e2eadc58fa1bea8f6fa72db374f8b49e8da734b`; exact tested head `61625798277648e1354f8b47d0aa5001ee5eaab7`. The vacancy route now claims the request UUID in the shared atomic PostgreSQL replay store before vacancy lookup, returns 409 on duplicate, and fails closed on replay-store errors.
- Exact push CI run #49094227420 SUCCESS: MCP Worker 49/49; Python 17/17, 14/14 and 6/6; PostgreSQL 17 4/4 including concurrent single-winner claim, duplicate rejection, expiry/reclaim, owner binding/ACL and deep nested hostile vacancy projection. Compare from reviewed PR #520 head shows seven intended files and zero removals.
- PR #524 has a comment warning not to merge without P4. No P4 draft PR was opened because the existing Cloudflare GitHub integration automatically deployed a preview for PR #524; the user explicitly prohibited deployments and no Cloudflare account access is authorized. P4 remains on its dedicated branch with push-CI evidence. This preview was reported by the GitHub bot, not accessed by this work, and is not production deployment evidence.
- No secrets, Supabase/Cloudflare accounts, production, staging, preview endpoint, deployment action or recovery snapshots accessed/changed. No merge. **M3 remains NOT ACCEPTED** pending review of the P4 branch and remaining live-host/end-to-end acceptance criteria.


## M3-P4 no-deployment PR-safety investigation — 2026-12-13

- Paired source handover updated at blob `a8542b457e358772fbfbe1982dfaf6a1859f6a3a` (commit `13a15fc1dde0a9420eabc9dc37deefd4fcd10090`); read it first for the full evidence. Both latest handovers were inspected before this investigation.
- P4 branch ref verified unchanged at exact tested SHA `61625798277648e1354f8b47d0aa5001ee5eaab7`; push Actions run #49094227420 remains completed SUCCESS (PostgreSQL 17 owner/replay and private runtime contract test jobs only).
- Source repo deploy workflow is retired (workflow_dispatch only; job `if: false`). M3 regression workflow's PR trigger for the intended base runs only Python/Node/isolated PostgreSQL tests; it has no deployment steps. Wrangler `previews` config only covers observability and contains no evidenced preview-disable switch.
- Existing PR #524 is a draft, but Cloudflare bot comment #7669405315 confirms preview deployment status `Deployed` for its commit. Draft status therefore does not suppress previews. Runner deployment workflow is separate and gates actual Cloudflare deployment steps to non-PR events; it cannot suppress the external Cloudflare Git integration preview on source PRs.
- GitHub rulesets and branch-protection configuration could not be read (403 responses); no assumptions are made about inaccessible settings. No Cloudflare account/dashboard/API, preview URL, secrets, database, production/staging, or deployment endpoint accessed.
- **Conclusion: no safe repo-level preview suppression is evidenced. Do not open a P4 PR.** Wait for user authorization for a Cloudflare-side configuration change or another explicitly approved path. No PR, code, branch, snapshot, merge or deployment changed in this investigation. **M3 remains NOT ACCEPTED.**


## M3-P4 Cloudflare preview auto-builds disabled — 2026-12-13

- User explicitly authorized disabling automatic Cloudflare preview deployments for the entire `engineering-career-radar` GitHub repository, not only M3-P4.
- Inspected both latest AI handovers before the change. Verified P4 candidate commit `61625798277648e1354f8b47d0aa5001ee5eaab7` and exact push Actions run `49094227420` completed SUCCESS.
- Identified the Cloudflare Workers Builds configuration linked to GitHub repository `happytiswis-sudo/engineering-career-radar` (repo ID `1433030579`), Worker `career-radar-dashboard`, script tag `d1f1933042a44bbdaf618f48ca5f1d80`.
- Changed only the Worker build configuration field `previews_enabled` from true to false using the Cloudflare Workers Builds configuration API. Immediate read-back confirmed `previews_enabled=false` and the exact linked GitHub repository.
- Read-back confirmed production build settings were unchanged: production build command, `npx --yes wrangler deploy --config wrangler.jsonc` deploy command, root directory, path includes/excludes. No production build/deploy setting was modified.
- No preview DELETE endpoint or cleanup operation was called. Post-change preview inventory behavior is documented in the clarification below; existing preview availability is unverified.
- P4 branch, exact tested SHA and green CI remain unchanged. No PR opened, no merge, no main code change, no secrets or Supabase access, and no recovery snapshot changed.
- **M3 remains NOT ACCEPTED.** Next permitted action is to open the P4 draft PR only after confirming this preview-disabled setting remains in force; do not treat the setting change as M3 acceptance or production approval.


## M3-P4 preview inventory read-back clarification — 2026-12-13

- Correction to the preceding preview-suppression note: before the change, the Cloudflare preview list contained 509 entries and included P4 branch `fix/m3-p4-bridge-vacancy-replay-acceptance-20261213` (preview ID `17e060421ee043ec8a7c90bf89aef0b7`).
- After setting `previews_enabled=false`, the preview-list API returned zero entries, and direct GET of that prior P4 preview ID returned HTTP 404 / no preview associated with that ID.
- No preview DELETE endpoint or cleanup operation was called. The observed API behavior does not establish whether Cloudflare automatically removed those preview records or merely hides them while global previews are disabled. **Do not claim that existing preview resources remain available or that they were deleted.** Their post-change availability is unverified.
- No preview was recreated, no URL was opened, and no build/deploy was triggered. The global `previews_enabled=false` setting remains verified. Production settings remain unchanged. If an existing preview is needed later, investigate availability separately and obtain explicit authorization before any recreation/deployment.


## M3-P4 draft PR #525 opened — 2026-12-13

- Re-read both AI handovers and verified the P4 branch ref resolves to exact tested head `61625798277648e1354f8b47d0aa5001ee5eaab7` before opening the PR.
- Re-verified Cloudflare Workers Builds config for Worker `career-radar-dashboard`, linked to GitHub repo `happytiswis-sudo/engineering-career-radar`: `previews_enabled=false`. Production deploy command and production settings were not changed.
- Opened draft PR #525: https://github.com/happytiswis-sudo/engineering-career-radar/pull/525
  - Head: `fix/m3-p4-bridge-vacancy-replay-acceptance-20261213` at `61625798277648e1354f8b47d0aa5001ee5eaab7`.
  - Base: `fix/m3-p3-restore-tree-and-security-verify-20261213` at exact PR #524 head `8e2eadc58fa1bea8f6fa72db374f8b49e8da734b`.
  - Draft=true, state=open, merged=false. Five changed files, 101 additions, 25 deletions, 9 commits. No changes to main.
- Exact-head P4 push CI run `49094227420` remains completed / SUCCESS at the exact P4 SHA. A separate PR-triggered workflow run `49096741794` (M1 Workspace Validation) was still in progress at read-back; dependency installation was in progress and test/build steps were pending. Do not report the PR-triggered run as passed.
- After PR creation, Cloudflare config read-back still showed `previews_enabled=false`. Cloudflare preview inventory endpoint returned zero entries (0 total); GitHub PR #525 had no comments, including no Cloudflare bot preview notice, at the time checked. This is evidence that no new preview was visible in the checked inventory/comments; it is not proof of all Cloudflare-side asynchronous events or existing preview resource availability.
- No merge, deploy, production/staging change, production migration, Supabase access, secrets, recovery snapshot changes, preview deletion, or preview recreation. Existing preview-resource availability remains unverified.
- **M3 remains NOT ACCEPTED.** PR #525 is draft and unmerged; independent review and remaining M3 acceptance evidence are still required.


## M3-P4 PR #525 validation follow-up — 2026-12-13

- Follow-up read-back after the initial PR creation check: PR-triggered GitHub Actions run `49096741794` completed / SUCCESS. Its `workspace` job passed all listed steps: workspace source/contract tests, interactive React workspace tests, MCP Worker syntax, MCP protocol/owner-auth regression, React build, and self-contained MCP Apps bundle verification.
- The exact-head push regression run `49094227420` also remains completed / SUCCESS at `61625798277648e1354f8b47d0aa5001ee5eaab7`.
- Final PR #525 read-back: OPEN, DRAFT, UNMERGED; exact head `61625798277648e1354f8b47d0aa5001ee5eaab7`; exact base `8e2eadc58fa1bea8f6fa72db374f8b49e8da734b`.
- Final Cloudflare read-back still shows `previews_enabled=false`; preview inventory remains zero (0 total), and PR #525 has zero comments/no Cloudflare preview notice at the time of this check. No new preview is visible in the checked evidence.
- The earlier note that PR run `49096741794` was in progress is superseded by this completed SUCCESS result.
- No merge, deployment, production/staging change, preview recreation/deletion, or recovery snapshot change. **M3 remains NOT ACCEPTED.**


---

# M3 / M4 SHARED SUPABASE COEXISTENCE AUDIT — 2026-12-13

- Paired repository-only audit: source branch `happytiswis-sudo/engineering-career-radar:audit/m3-m4-coexistence-20261213`, document `docs/M3_M4_SHARED_SUPABASE_COEXISTENCE_AUDIT.md`, commit `df922f819f2b57f63afe34034dae63f42558519b`.
- Reviewed source PR #530 and #531, their M3 migrations/Bridge/runtime changes, M4 PR #509 catalog manifest and fixtures, and synthetic CI run metadata. Source PR #530/#531 remain open, draft and unmerged. #530 exact tested head `b16eabd5f2424680609c04d711986e395dc90aa7` run #49110592194 SUCCESS; #531 executable SHA `5f27999e74d42fe4286d8d4985fe4a49ddb81a85` runs #49118867496 and #49118872617 SUCCESS. No live acceptance or M3/M4 coexistence test is proven.
- **Do not apply current #531 migrations to M4 staging.** They target `career_radar_private.scan_runs/scan_jobs`, backfill and constrain M4 `scan_runs.owner_id`, and change ACLs on M4 `public.career_radar_get_scan_jobs(text, integer)`. The M3 Bridge uses the project-wide service_role credential; renaming it `M3_SUPABASE_SERVICE_ROLE_KEY` does not restrict it. M3 routes are also added to shared `cloudflare/search-worker.js`, creating M4 Bridge deployment coupling.
- M4 catalog provenance is incomplete: only `scan_jobs` DDL is exact historical SQL; scan_runs/source_metrics/view are reconstructions. Do not use the disposable catalog fixture as live restoration instructions.
- Proposed future design: schema `career_radar_m3_acceptance`, M3-local tables and schema-qualified functions only; no change to M4 `career_radar_private`, public RPCs, M4 data, ACLs or Workers. Use a dedicated restricted M3 DB identity with no broad-role membership/BYPASSRLS; never use service_role. Split M3 Bridge/Python runtime from M4 Bridge. Keep all data synthetic. See source audit document for exact migration sequence and required tests.
- Required next step is synthetic PostgreSQL 17 coexistence regression that proves M4 catalog/ACL/data unchanged and cross-schema access denied. No live staging preflight, SQL, credential provisioning, deployment, merge or recovery snapshot action authorized/performed.
- No Supabase account/project, secrets/presence, private CV, Cloudflare account, runtime host, production, staging content, deployment or recovery snapshot accessed or changed. M3 remains **NOT ACCEPTED**.

- Supplemental source review confirmed the current M4 Bridge Worker calls the M4 scanner RPC and extension storage using `SUPABASE_SERVICE_ROLE_KEY`; the M4 dashboard Wrangler config binds the existing `career-radar-bridge`. Deployed staging bindings were not inspected. M3's differently named service-role variable would still be project-wide elevated access on the shared project. The M3 code also explicitly rejects the known staging project ref.
- M3 workflow path filters do not currently include every new baseline/projection migration; the coexistence follow-up must cover all M3 migration and test paths on both push and PR events. Existing workflow jobs are tests-only and use disposable PostgreSQL 17.
- Final audit doc blob after supplemental detail: `0212e9a0f2e0cb886ea1098bb05980d1a9fe8510`; source audit branch remains docs-only and cleanly ahead of main by two commits. Runner handover branch is docs-only and cleanly ahead of main by two commits.


---

# M3 Phases A–E coordinated execution — 2026-12-13

- Owner requested A, B, C, D and E be worked concurrently wherever independent. Execution is parallelized as repository engineering + synthetic regression; this does not waive any live-resource restriction or convert synthetic evidence into live acceptance.
- Created source implementation branch `feat/m3-m4-coexistence-phases-a-e-20261213` from PR #531 head `29b00ec4ce2c6961adf922be0d5e7570e3e92740`. Created paired runner branch `feat/m3-m4-coexistence-phases-a-e-20261213` from the repository-only audit handover branch. No main changes.
- Added `docs/M3_PHASES_A_E_PARALLEL_EXECUTION_PLAN.md` (commit `f8ed865b2f8f0b3c9b3d23f43a0fc3cd42bae7a4`). It defines parallel workstreams, exact isolation target, test gates and remaining live dependencies.
- Step 1 audit remains controlling: current PR #531 must not be applied to shared M4 staging. Its migrations mutate `career_radar_private`/M4 scan_runs and M4 RPC ACLs; M3 uses project-wide service_role over PostgREST; M3 route code is in the shared M4 Bridge source.
- Parallel A–E work can proceed only in source code and disposable/synthetic CI. B/C/E live configuration, live authentication, live database integration and real privacy/host acceptance remain blocked by the current explicit repository-only scope and unresolved two-free-project Supabase capacity. No Supabase, Cloudflare, runtime, staging, production, secret values/presence, private CV data or recovery snapshots may be accessed. No SQL, provisioning, merge or deployment.
- Target is new `career_radar_m3_acceptance` schema, M3-only objects/functions and dedicated restricted DB login, direct PostgreSQL access from isolated M3 Python runtime (subject to synthetic feasibility proof), separate M3 Bridge/runtime deployment target, synthetic fixtures only. Never use project `service_role`; never alter M4 schema/functions/ACLs/Worker bindings.
- The implementation branch is newly created and has not yet completed the redesigned migrations, runtime integration, M4 coexistence regression, or fresh CI. Do not claim A–E complete. M3 remains **NOT ACCEPTED**.


---

# M3 A–E coordinated implementation milestone — 2026-12-13

- Owner instructed all phases A–E to progress concurrently. Implemented the repository-only coexistence redesign on dedicated branch `feat/m3-m4-coexistence-phases-a-e-20261213`, stacked on PR #531 head. Opened draft PR #532 against the implementation branch; PR #532 is OPEN / DRAFT / UNMERGED.
- Replaced the unsafe M3 migrations that touched `career_radar_private` and public M4 RPC ACLs. Current migrations create only `career_radar_m3_acceptance.request_replays`, a dedicated NOLOGIN owner role, a dedicated NOINHERIT/NOBYPASSRLS runtime login, and schema-qualified atomic replay function. Runtime has no direct table access, EXECUTE only on the M3 replay function, connection cap 4 and bounded timeouts. No password is stored in SQL/Git.
- M3 vacancy lookup now uses the existing M4 Bridge `/supabase-jobs` read endpoint over its existing service binding; M3 Worker locates the selected run/job and applies a strict allowlist. No M3 route is added to M4 Bridge. Removed M3 route handlers and the project-wide service-role RPC adapter from `cloudflare/search-worker.js`.
- Python runtime uses a fixed-host PostgreSQL TLS connection with exact `sslmode=verify-full` and dedicated M3 role for replay only. No M3 vacancy table or cross-schema M4 read exists.
- Added disposable PostgreSQL 17 coexistence regression that snapshots M4 schema objects/view definition, data rows, M4 scanner RPC definition/ACL, and relevant role memberships before/after M3 migration. Tests assert unchanged M4 state, no direct table access, no broad-role membership, no accessible non-M3 SECURITY DEFINER functions in the fixture, replay concurrency/expiry and cross-schema denial. Added MCP Worker and M4 Bridge removal tests and corrected CI path filters.
- Critical live gate: PostgreSQL PUBLIC EXECUTE grants cannot be denied to a single role. A read-only full live catalog ACL preflight must prove no non-M3 SECURITY DEFINER function is PUBLIC-executable by the M3 runtime login. If any such function is exposed, shared-project co-hosting is prohibited; do not change M4 ACLs to force it.
- Exact-head GitHub Actions run has not yet been returned for PR #532. Code and tests are implemented but not accepted until a fresh exact-head green regression is observed.
- Still prohibited: Supabase/Cloudflare account or live-project access, secret values or presence, private CV data, runtime host, staging/production, deployments, and recovery snapshots. No SQL applied live, no credentials provisioned, no merge or deployment. M3 remains **NOT ACCEPTED**.


---

# M3 A–E synthetic regression checkpoint — 2026-12-13

- Exact-head synthetic CI passed at source SHA `63ce5bffbf4ce3c56c050b1efc4e0ee24d985b25`: M3 workflow #49124462444 SUCCESS (runtime contract and disposable PostgreSQL 17 coexistence jobs); M1 Workspace Validation #49124462443 SUCCESS (workspace/React/MCP protocol/owner-auth/build/bundle jobs).
- PostgreSQL 17 regression confirms M3 migrations create only the replay schema, preserve M4 schema objects/view, M4 row data, scanner RPC definition/ACL, default ACLs and relevant role memberships; M3 runtime role cannot read M3/M4 tables directly, has no broad role membership, no create privileges, and no access to non-M3 SECURITY DEFINER functions in the synthetic fixture. Atomic replay single-winner and expiry tests pass.
- Python runtime uses a pinned TLS/hostname-verified connection to the dedicated M3 login only for the schema-qualified replay function. M3 vacancy reads use the existing M4 `/supabase-jobs` read endpoint and strict projection. M3 routes and service-role RPC adapter are absent from the shared M4 Bridge source.
- Earlier failed test attempts were corrected; only the exact-head green runs above count as evidence. A docs/handover update may trigger a final rerun because the source PR head will advance.
- Mandatory live gate remains: read-only full catalog ACL review must prove no non-M3 SECURITY DEFINER function is PUBLIC-executable by the M3 login. If it fails, do not co-host. Current live restrictions still prohibit Supabase/Cloudflare accounts, live projects, secrets/presence, private CV, runtime hosts, staging/production, deployments and recovery snapshots.
- PR #532 source and PR #486 runner handovers remain OPEN / DRAFT / UNMERGED. No live SQL, credential provisioning, merge or deployment. M3 remains **NOT ACCEPTED**.


---

# Final M3 A–E synthetic regression and rollback checkpoint — 2026-12-13

- Final implementation branch now contains only two M3 migrations: replay-only schema/roles and schema-qualified atomic claim. The former vacancy database migration was removed; selected vacancy reads use the existing M4 `/supabase-jobs` API and strict Worker projection.
- Final implementation SHA before this handover-only update: `d766e7a874c72745bc8fe2887060a5ac95b92b45`.
- M3 runtime provider workflow #49124918266 — SUCCESS. Both `private-runtime-contract` and `postgres-owner-replay` passed. The latter includes M4 before/after schema, view, data, function ACL, default ACL and role membership snapshots, restricted M3 role checks, PUBLIC SECURITY DEFINER exposure gate, replay concurrency/expiry, cross-schema denial and rollback that drops only M3 objects/roles while preserving M4 snapshots.
- M1 Workspace Validation workflow #49124918297 — SUCCESS. Workspace source/contract tests, interactive React tests, MCP syntax/protocol/owner-auth, React build and MCP Apps bundle passed.
- Source PR #532 and runner handover PR #486 remain OPEN / DRAFT / UNMERGED. No merge or deployment.
- Live co-hosting remains conditional on a read-only full M4 catalog ACL preflight proving no non-M3 SECURITY DEFINER function is PUBLIC-executable by the M3 runtime login. If any such entry point is exposed, do not co-host and do not alter M4 ACLs.
- All current repository-only restrictions remain: no Supabase/Cloudflare accounts or live projects, secrets or presence, private CV, runtime host, staging/production, deployments or recovery snapshots. No live SQL applied and no runtime credentials provisioned. M3 remains **NOT ACCEPTED** pending separately authorized live preflight, runtime provisioning, authenticated integration and host UX.


## Step 4 — repository-only investigation of empty staging catalog — 2026-12-15

- Scope: GitHub repository contents, migration directory, workflow definitions, PR metadata and the paired runner handovers only. No Supabase, Cloudflare, secrets/secret-presence, application data, private CV, deployment or recovery snapshot access.
- Confirmed source PR #532 remains OPEN / DRAFT / UNMERGED at source head f042ba9ebec51de14157ff12e9ead866df273a92; runner PR #486 remains OPEN / DRAFT / UNMERGED at runner head 96bcead8313212e868c976d411c2c05795ecbf06. No merge or deployment.
- Both canonical runner handovers (AI_HANDOFF.md and ADVANCED_INTELLIGENCE_HANDOVER.md) and source AI_HANDOFF.md were read before the investigation.
- Repository migration history contains incremental application migrations dated 2026-11-01 through 2026-12-10. The tracked migrations reference pre-existing career_radar_private.scan_runs and scan_jobs; e.g. 20261102170000_career_radar_finalize_scan_run.sql updates scan_runs, 20261102181634_career_radar_history_management.sql queries scan_runs/scan_jobs and defines RPCs, and 20261105214500_career_radar_private_service_role_grants.sql grants access to scan_runs/source_metrics. No tracked baseline migration creates the original M4 career_radar_private.scan_runs or scan_jobs tables.
- supabase/README.md identifies the configured application project as career-radar-n8n (ref plzjmyytuumxckbrrzlp), not career-radar-m4-staging (ref npkwdaugcymjjxatwaci). No supabase/config.toml was present at the inspected feature branch path. Repository code/search did not contain the staging project ref or staging slug as a deployment/migration target.
- M3 runtime provider workflow uses a disposable GitHub Actions PostgreSQL 17 service and applies only the two M3 migrations. It does not connect to or initialize a Supabase staging project. The source PR #532 now contains only 20261213110000_m3_acceptance_schema_baseline.sql and 20261213120000_m3_owner_scope_and_atomic_replay.sql; the former 20261213130000 vacancy RPC projection migration is deleted in the PR because vacancy reads moved to the existing M4 Bridge endpoint.
- Finding: the repository does not define a reproducible provisioning/migration chain for a fresh M4 staging database. The observed empty application catalog is consistent with inspecting a fresh/incorrectly initialized project rather than a database provisioned from the historical M4 schema. However, repository evidence alone cannot prove why that particular Supabase project is empty, whether it is intentionally a clean staging target, or whether an out-of-repository provisioning process created its M4 schema. Do not claim a definitive live root cause.
- Safe conclusion: do not apply M3 migrations or attempt to reconstruct M4 objects on this project. First establish the intended staging project identity and its provisioning provenance using owner-approved, repository/configuration evidence. If the intended target is a fresh isolated project, design a separately reviewed full M4 bootstrap or use an isolated new project; do not infer/restore schema from incomplete incremental migrations.
- No source code, migrations, workflows, project settings or runtime resources were changed. This handover entry records the investigation only. M3 remains NOT ACCEPTED; all verified recovery snapshots remain immutable.


### Step 4 handover read-back correction — 2026-12-15

- The preceding Step 4 entry records the pre-documentation-update PR heads. After the handover-only commits, source PR #532 is OPEN/DRAFT/UNMERGED at `1ac4ff45f788cfcf9fcb69cacbbaa312b5027909`; runner PR #486 is OPEN/DRAFT/UNMERGED at `586834bcea8eb921c529ab8ab6f476823c82799b`.
- All three updated handover files were fetched again from their PR branches and the Step 4 entry was verified present. No merge or deployment.


## Step 5 — repository-only forensic investigation of M4 schema provenance — 2026-12-15

- Scope: GitHub source/runner repository files, current and historical migration directories, commit search/patches, repository docs, infrastructure/workflow manifests and existing handover records. No Supabase, Cloudflare, secret values or secret-presence, application data, private CV, deployments or recovery snapshots were accessed.
- Read the source AI_HANDOFF.md and both canonical runner handovers before starting. Existing PRs #532/#486 were checked: both OPEN, DRAFT, UNMERGED; no merge/deployment.
- Corrected the Step 4 project-selection conclusion: repository evidence identifies career-radar-n8n (plzjmyytuumxckbrrzlp) as the established Career Radar Supabase project. supabase/README.md explicitly names it. docs/PLATFORM_SYNC_AUDIT_2026-11-04.md records career_radar_private.scan_runs=4, scan_jobs=6795, and source_metrics=0 on Nov 4. PROJECT_OPERATIONS_REFERENCE.md records a Nov 13 read-only verification of the same project with scan_runs (11), source_metrics (166), scan_jobs (1184), retrieval_identity_registry (0), and a Nov 14 read-only verification of scanner RPC contracts and FK behavior. These are historical records in Git, not new live queries.
- The previously inspected career-radar-m4-staging (npkwdaugcymjjxatwaci) is a distinct project reference and is not the project named by the repository's application Supabase README or historical operational records. Its empty catalog therefore does not establish that the established M4 database is empty. The repository evidence strongly supports a wrong-target / intentionally uninitialized staging project explanation; it does not prove why that separate staging project was created or its intended future role.
- Forensic migration finding: current supabase/migrations contains 40 main-branch migrations (42 on the M3 feature branch), but no baseline CREATE TABLE for career_radar_private.scan_runs or scan_jobs. Earliest tracked application migration 20261101221950_career_radar_user_workspace_auth.sql creates public application/notification tables, not scanner history tables. 20261102170000 and 20261102181634 consume existing career_radar_private.scan_runs/scan_jobs; 20261105214500 grants service_role access to existing scan_runs/source_metrics. The 20261114150000 extension migration creates the career_radar_private schema if absent and creates extension tables, but its unified view references pre-existing scan_jobs; it does not create scanner history tables.
- Git history/commit search for scan_runs and career_radar_private found later RPC/extension/UI changes but no tracked original M4 scan_runs/scan_jobs table-creation patch. The repository root and docs/integrations/scripts inventory contains no separate archived M4 bootstrap SQL, Terraform, Supabase config, Docker/infra provisioning manifest or database bootstrap workflow. supabase/README.md is integration documentation, not a bootstrap. The remaining migrate-history-to-supabase.yml imports retained records using the existing schema; it does not provision schema. The old private scan workflow is a disabled tombstone; active runner is a separate repository.
- Provenance conclusion: established M4 scanner tables existed in career-radar-n8n by Nov 4, 2026, before the tracked incremental migrations. Their original DDL/provisioning event is not recoverable from the currently inspected tracked repository artifacts. Manual SQL or an out-of-repository provisioning process is plausible but not proven. Do not fabricate a baseline or infer DDL from later RPCs/views.
- Safe next direction: treat career-radar-n8n as the historically established M4 project, and treat career-radar-m4-staging as a separate uninitialized target until its purpose is confirmed through approved records. If a fresh M4 environment is required, reconstruct a complete bootstrap only from verified DDL/constraints/grants captured in an authorized source-of-truth artifact, then review and test it in disposable PostgreSQL; do not apply it to any live project as part of this investigation.
- No source code, migrations, workflows, project settings or runtime resources were changed. Only this append-only handover record was added. M3 remains NOT ACCEPTED; verified recovery snapshots remain immutable.


## Step 6 — repository-only historical M4 schema reconstruction — 2026-12-15

- Scope: read both current source/runner AI handovers first; inspect main and dedicated M4 feature branches, PRs #508/#509, migration history, historical n8n ingestion SQL, recovery baseline SQL, catalog manifest, RPC definitions/callers, disposable PostgreSQL workflows and their GitHub Actions logs. No Supabase, Cloudflare, secrets/secret-presence, application data, private CV, live runtime, deployments or recovery snapshots were accessed or operated. No merge.
- Important correction to Step 5: the original scanner baseline is absent from main's tracked migration chain, but a separate, existing draft recovery artifact was found on the M4 branch. Do not repeat the earlier broad statement that no reconstructed baseline exists anywhere in the repository. PR #508 (`feat/m4-p2.9.3-private-schema-baseline-20261212`, head 3080e14ff70cb4cd0d77b97509a6af6f48271c28) contains `supabase/recovery/legacy-private/baseline/00_legacy_scanner_core.sql`, `01_unified_results_feed_reconstructed.sql`, README and a disposable bootstrap contract. PR #509 (`feat/m4-p2.9.4-catalog-parity-audit-20261213`, head f31d2e9f2ff440007b0096e9fbc124b2fc08a6ef) adds `catalog_manifest.json`, fixtures and catalog-parity tests. Both PRs are OPEN / DRAFT / UNMERGED and based on `feat/m4-p2.8-controlled-staging-provisioning-20261212`, not main or the M3 feature branch.
- Provenance: `scan_jobs` CREATE TABLE plus its original run_id/company/title indexes, RLS and service_role grant are preserved as exact SQL from legacy Supabase migration ledger version `20261102142434`, migration name `career_radar_full_scan_jobs`. The additional `(run_id, score DESC NULLS LAST, created_at DESC)` index is catalog-observed, not part of that original SQL. `scan_runs` and `source_metrics` table DDL are reconstructed from a read-only legacy project catalog capture documented as 2026-12-12; their original CREATE TABLE migrations were not found in Git or the migration ledger. `unified_results_feed` is reconstructed from `pg_get_viewdef`; its original CREATE VIEW source was not found. These categories must remain distinct.
- Reconstructed core schema:
  - `career_radar_private.scan_runs` (20 columns): identity bigint `id`; unique non-null text `run_id`; nullable `commit_sha`, `dashboard_url`, `completed_at`; non-null `received_at` default now(); integer counters `collected_jobs`, `shortlisted_jobs`, `catalog_tracks`, `tracks_with_results`, `western_germany_matches`, `source_failures`, `ai_queue`, `ai_assessed_jobs`, `ai_provider_attempts`, `ai_valid_responses` default 0; nullable `numeric(7,5)` `ai_valid_response_rate`; `mentor_status` text default 'unavailable'; `mentor_recommendations` jsonb default []; `safe_event` jsonb default {}. Primary key id, unique run_id, nonnegative counter checks and the AI-outcome reconciliation check. Catalog reconstruction, not original DDL.
  - `career_radar_private.scan_jobs` (12 columns): identity bigint `id`; non-null `run_id` FK to scan_runs(run_id) ON DELETE CASCADE; non-null `job_key`; nullable `source`, `company`, `title`, `location`, `posted_at`, `job_url`, `score`; non-null `job_data` jsonb; `created_at` timestamptz default now(); unique (run_id, job_key). Exact historical DDL/three base indexes/RLS/grant from migration ledger; run-score-created index from catalog capture.
  - `career_radar_private.source_metrics` (12 columns): identity bigint `id`; non-null bigint `scan_run_id` FK to scan_runs(id) ON DELETE CASCADE; non-null `provider`; nullable `engine`; integer counters `queries_attempted`, `successful_responses`, `jobs_found`, `failures` default 0; nullable `numeric(12,3)` `credits_used`, `credits_remaining`; non-null `details` jsonb default {}; `created_at` timestamptz default now(); unique (scan_run_id, provider, engine), with nonnegative counter checks. Catalog reconstruction; nullable engine means PostgreSQL UNIQUE NULL semantics must be preserved.
  - `career_radar_private.unified_results_feed` (13-column view): scanner rows from scan_jobs UNION ALL extension rows from extension_discoveries; fields origin, run_id, record_key, source, employer, title, location, posted_at, source_url, application_url, score, job_data, created_at. Reconstructed from pg_get_viewdef; depends on `career_radar_private.extension_discoveries`.
- Security/catalog summary in the manifest: owner postgres; schema USAGE for service_role and owner access for postgres; anon/authenticated no schema USAGE and no relation SELECT observed. Three scanner tables have RLS enabled, FORCE RLS false, no policies; service_role CRUD on scan_runs/source_metrics and ALL on scan_jobs; service_role SELECT on unified view; sequence usage/select grants included in the fixture. Exact raw ACL rows, grantor/grantability, default ACLs and effective role inheritance are not fully evidenced and remain unknown. No triggers were observed on the three scanner tables in the captured catalog summary.
- Dependency boundary: the existing migration `20261114150000_career_radar_chrome_extension_private_storage.sql` is reused unmodified in the disposable bootstrap because it creates extension_discoveries and related extension storage. The reconstructed unified view is then applied to reproduce the captured current definition. The four extension tables are migration dependencies, not scanner baseline objects. M4 application schema/Applications bridge tables are explicitly excluded from the recovery manifest.
- Tracked RPC contracts and gaps: migrations define/revise `career_radar_finalize_scan_run` (latest 7-argument form), `career_radar_get_scan_history`, `career_radar_get_scan_jobs` (tracked 2-argument form), `career_radar_delete_scan_jobs`, `career_radar_delete_scan_run_jobs`, `career_radar_delete_scan_runs`, `career_radar_get_scan_diagnostics`, `career_radar_upsert_source_metrics`, `career_radar_record_scan_telemetry`, and `career_radar_reconcile_retrieval_identity_hashes`. The publisher and history importer call `career_radar_upsert_scan_jobs(p_run_id text,p_jobs jsonb)` and expect an integer; the prior 2026-11-14 read-only operational record says it creates the run row and upserts by (run_id, md5(lower(trim(url)))). Its exact SQL body, all validation/update details and full grants are absent from tracked migrations/recovery baseline. The prior operational record also notes a 3-argument get_scan_jobs overload; its exact definition is not tracked. Do not synthesize these missing RPC bodies.
- Confidence: VERY HIGH for scan_jobs historical CREATE TABLE/index/RLS/grant SQL (ledger provenance); HIGH for scan_runs/source_metrics current catalog shape and unified view definition as of the documented 2026-12-12 capture, but NOT original-source DDL; HIGH for tracked migration RPC source bodies; MEDIUM for operational-only upsert/read RPC contract summaries; LOW/UNKNOWN for missing function bodies, complete ACL/default-privilege/role-membership metadata, grantor/grantability, full sequence parameters/ownership and original view source.
- Validation evidence: PR #508 exact head passed workflow run `49000942379` (PostgreSQL 17 disposable schema contract; bootstrap and behavioral assertions passed). PR #509 exact head passed workflow run `49043082298`; all 9 catalog-parity regressions passed, including real isolated catalog drift failure injection; clean disposable catalog report returned `status=PASS` and `CATALOG PARITY ASSERTIONS: PASS (6 assertion groups)`. These are disposable fixture tests only, not live catalog parity or permission to restore. The manifest explicitly marks acceptance `INCOMPLETE_NOT_APPROVED_FOR_LIVE_RESTORATION` and enumerates unresolved catalog gaps.
- Safe conclusion: a provenance-labelled scanner schema reconstruction now exists in the separate draft M4 branch chain, and its disposable PostgreSQL 17 tests pass. It is not a complete M4 application bootstrap, not the original historical DDL for scan_runs/source_metrics/view, not a full RPC restoration, not a live staging baseline, and not approved for live restoration. Keep PRs #508/#509 draft/unmerged; do not copy/apply their SQL to any Supabase project. M3 remains NOT ACCEPTED. No source code/migrations were changed by Step 6; only append-only AI handover records were updated. Verified recovery snapshots remain immutable.
