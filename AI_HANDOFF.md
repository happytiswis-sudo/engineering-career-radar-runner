# PRIVATE M1 PREVIEW ACCESS CHECK FAILURE — 2026-12-11

- Preview deployment workflow run #1 (run ID 48826820468; head 775654e50460d8b73a270c3d77f492e667bc4c6e) passed workspace contracts/interactions, MCP syntax/security regression, Vite build, preview-only deployment boundary, Cloudflare credential presence, and deployment of Worker `career-radar-mcp-preview` (version `72e95c88-ca19-4f32-9b5f-fb2abd7f07e3`).
- Only the final unauthenticated Access check failed: `GET /healthz` returned Cloudflare `HTTP/2 404`, while the workflow required exactly `302` plus a Location header at the Access login origin. Do not describe the workspace build/tests or deployment step as failed.
- Live read-only Cloudflare API inspection confirmed the Access app `Career Radar MCP Private Preview` exists, includes exact owner email policy, audience, and hostname `career-radar-mcp-preview.happytiswis.workers.dev`; Worker `workers.dev` is enabled and preview URLs disabled. No Cloudflare configuration mutation was made during diagnosis.
- Deployed Worker has only the ASSETS resource binding, no service binding to the production Bridge. PREVIEW_MODE remains true, owner verification code remains in place, and no live-data secrets/bindings were added.
- Diagnosis remains open: the observed Cloudflare 404 indicates Access interception was not demonstrated by the probe, but API configuration alone does not establish edge request behaviour. Do not weaken the gate by treating arbitrary 404/403/401 as success.
- Fix branch: `fix/m1-preview-access-check`; commit `fbb422732a18fdeaba2d13dc53676cd6c852e921`. The probe now checks the root, /healthz and /mcp, accepting only explicit Access login redirects or recognizable Access challenge/denial responses; raw 404s still fail. Review and validate this predicate before rerun.
- Next: inspect the branch diff, add/execute regression tests for valid Access redirect/challenge/denial and invalid Worker 404/normal content, open PR, run validation. Once merged, dispatch the gated workflow again and inspect public behaviour from GitHub Actions runner. Do not create/alter DNS, Access apps/policies, or Worker config unless evidence proves that is required.
- Security boundary: do not connect Master CV, vacancy data, Supabase, GitHub CV token, Dashboard API key, or production Bridge. No production deployment. Do not edit/delete/overwrite recovery snapshots.
- Both AI handovers must be updated after significant milestones. Private repo handover source is `AI_HANDOFF.md`; runner handover source is this file.

---

# WATCHDOG AGE CALCULATION HARDENING — 2026-12-09

- Code review found that completed Guardian run age must be measured from workflow completion/update time, not its start time. The watchdog now uses `updated_at` for completed runs and `run_started_at` (fallback `created_at`) for queued/in-progress runs. This avoids prematurely dispatching a duplicate refresh after a long-running Guardian job.
- Runner implementation follow-up commit: `e94f4ab32ae6c7d3b81e9933fbcea1d99b19a8f5`.
- This change requires a fresh GitHub Actions validation cycle. Prior green results apply to the previous implementation head and are not final acceptance for this updated head.
- Production remains untouched; no R2, Cloudflare, Supabase, scan, or recovery snapshot operation.

---

# GUARDIAN WATCHDOG CI ACCEPTANCE UPDATE — 2026-12-09

- Runner PR #393 CI is green on the corrected workflow title/candidate routing:
  - Runner validation run `48425841686`: validate passed; credential-presence passed; exact private-candidate regression passed; optional duplicate private-candidate job skipped by design.
  - Full private suite run `48425841676`: passed, 977 tests, zero failures/errors/skips.
  - Logs confirm synthetic multilingual benchmark: 13 cases; Chromium regression: PASS with zero uncaught page errors; public retrieval regression: 135 tests passed.
  - The PR-triggered Cloudflare deployment workflow had all production Guardian/deploy/post-deploy steps skipped. No production deployment.
- Implementation workflow file is `.github/workflows/r2-guardian-freshness-watchdog.yml`, threshold 65 minutes, check cadence 10 minutes, active-run grace 25 minutes. It only dispatches the existing Guardian workflow. The 90-minute Bridge gate remains unchanged.
- Runner PR #393 and private handover PR #433 remain open. No merge has been performed. No Cloudflare production deployment, production scan, Supabase mutation, R2 write, or recovery snapshot operation.
- Before merge, verify final PR head SHAs and compare changed files: runner PR must contain only watchdog workflow and AI_HANDOFF; private PR must contain only AI_HANDOFF. After merge, verify the scheduled watchdog workflow appears in Actions, then perform a controlled manual execution while ensuring it does not cause an unnecessary Guardian dispatch when a recent successful run exists. Only after this should we consider enabling it for normal scheduled operation. No production Worker deployment is needed for this GitHub Actions watchdog.

---

# GUARDIAN WATCHDOG PR VALIDATION GREEN — 2026-12-09

- Corrected runner PR #393 candidate routing using the `test:` PR title convention. The latest run against head `b5e7194af3431e1695ffd425c5ce5823cd6f2835` passed:
  - Runner workflow validation run `48425841686`: success.
  - Private scanner regression run `48425841676`: success; **977 tests, 0 failures, 0 errors, 0 skipped**.
  - Synthetic Phase 2 benchmark: 13 cases, completed successfully.
  - Frontend syntax/contracts, dashboard asset checks, extension/API/schema, Arbeitsagentur, public retrieval, Chromium dashboard boot/interactions all passed; Chromium reported `uncaughtPageErrors=0`.
  - Public runner smoke run `48425841675`: success.
  - Cloudflare deployment workflow run `48425841653`: completed successfully with Guardian pre-deploy gate, dashboard deploy, Bridge deploy, and post-deploy verification all skipped on the PR event.
- Initial private regression attempts `48425508768` and `48425645083` failed only because the PR title did not yet select the runner-side `test:` route; no tests executed in those attempts. The corrected route is now covered by runner validation and the final private regression run passed.
- Local watchdog checks: YAML structure/permissions assertions passed; JavaScript syntax passed; five mocked decision-path tests passed, including no duplicate at 60 minutes and dispatch at 70 minutes.
- PR #393 is validated and ready to merge. PR #433 is documentation-only and synchronizes the private AI handover.
- Production remains untouched: no Cloudflare deployment, production scan, Supabase mutation, R2 backup-object operation, or recovery snapshot modification/deletion. Existing Guardian and Bridge 90-minute policy unchanged. Frontend frozen; Direct Match/70% unchanged.

---

# RUNNER CI CANDIDATE ROUTING CORRECTION — 2026-12-09

- Runner PR #393 title is now `test: add Guardian freshness watchdog workflow`. This is required by the existing `private-scanner-regression.yml` router so a runner-side workflow PR validates against private `main`, rather than attempting to check out the runner PR SHA from the private repository.
- The first two private-regression attempts were triggered before this PR-title correction and failed at checkout because the runner SHA was not a private-repository commit. No private regression tests ran in those attempts; this was a workflow candidate-routing issue, not an application regression.
- A new runner handover commit is being pushed after the title correction to trigger the corrected CI routing. Keep the failed attempts visible in history; do not misreport them as test failures in the product.
- Dashboard deployment workflow remains safe on pull_request: its production Guardian gate and dashboard/Bridge deployment steps are explicitly skipped.

---

# GITHUB VALIDATION UPDATE — DEPLOYMENT SAFELY SKIPPED — 2026-12-09

- Runner workflow validation run `48425508639`: credential-presence and safeguard-validation jobs passed; full private regression is still running.
- Runner full private regression run `48425508768`: still running at the last observation.
- Existing dashboard deployment workflow run `48425508616` completed successfully on the PR event. Its dashboard/Bridge deployment steps, Guardian production gate, and post-deployment steps were all explicitly skipped because the event was `pull_request`. **No Cloudflare production deployment occurred.**
- The PR's changed-file comparison remains limited to the new watchdog workflow and runner `AI_HANDOFF.md`; private PR #433 changes only private `AI_HANDOFF.md`.
- The 65-minute dispatch threshold and 25-minute active-run grace are unchanged. Existing hourly Guardian workflow and 90-minute Bridge gate remain unchanged.
- Await final regression workflow results before declaring CI green. No merge or production deployment has been performed.

---

# GUARDIAN WATCHDOG THRESHOLD REFINEMENT — 2026-12-09

- Refined the dispatch threshold from 35 to **65 minutes** to align with the existing hourly Guardian schedule and avoid an unnecessary second R2 report during normal operation. The watchdog checks every 10 minutes; if the hourly Guardian schedule is missed, it requests a refresh with approximately 25 minutes remaining before Bridge's hard 90-minute freshness limit.
- Recent active Guardian runs retain a 25-minute grace period to avoid duplicate dispatches. The existing Guardian workflow's own concurrency group remains authoritative.
- Runner implementation follow-up commit: `df1c1072f32a3de8e9ef6de0fb0378c5bfe70ab9`. The implementation PR remains #393; current handover branch is synchronized separately.
- Existing Guardian Python logic, R2 object policy, HMAC, Bridge gate, and production deployment state are unchanged.

---

# GUARDIAN WATCHDOG — PRS OPEN — STATIC AND LOGIC VALIDATION PASSED — 2026-12-09

- Runner implementation PR #393: https://github.com/happytiswis-sudo/engineering-career-radar-runner/pull/393
- Private handover PR #433: https://github.com/happytiswis-sudo/engineering-career-radar/pull/433
- Runner implementation commit: `d3300346912601d386208fc00d9b85da3b4f5963`; current runner branch head after handover synchronization: `bd387f50f079893f2138d21cc91f42b5b9fe5902`.
- Private handover branch head: `5a7ef8efe05c8ecc3ab2abecada572e41f46a27e`.
- Validation completed locally: PyYAML parse and assertions for schedule/manual trigger/permissions passed; Node syntax check passed with the GitHub Script async wrapper; four mocked decision-path tests passed (recent completed run does not dispatch, stale completed run dispatches, recent active run suppresses duplicate, no history dispatches).
- GitHub workflow-run lookup for the implementation head returned no PR-triggered workflow runs. Therefore there is no GitHub Actions CI result yet; local static and mocked logic checks are not a substitute for execution on GitHub Actions. PRs remain open and unmerged.
- Safety unchanged: only the new runner workflow and handover documentation are changed. Existing Guardian workflow and Python guard script are unchanged. No Cloudflare Worker/Bridge deployment, production scan, Supabase mutation, R2 object mutation, or recovery-snapshot operation. Strict Bridge 90-minute admission gate is unchanged; frontend and Direct Match/70% remain protected.
- Next validation after merge is a controlled watchdog workflow_dispatch (or scheduled run) in runner Actions, confirming it correctly observes the last Guardian run and does not dispatch unnecessarily. A stale-run scenario can be exercised with a controlled test fixture or isolated test branch; do not stale or overwrite the production Guardian object to test it.
- Do not claim watchdog is active until PR #393 is merged and the first GitHub Actions execution is verified. Production deployment remains separate and is not authorized by this change.

---

# GUARDIAN FRESHNESS WATCHDOG — IMPLEMENTATION IN REVIEW — 2026-12-09

- User explicitly authorized full implementation authority and confirmed production must remain untouched until separate release authorization.
- Dedicated runner branch: `feat/guardian-freshness-watchdog-20261209`; base: runner `main`. New workflow: `.github/workflows/r2-guardian-freshness-watchdog.yml`.
- Design: scheduled every 10 minutes; uses the repository-scoped GitHub Actions token with only `actions:write` and `contents:read`; checks the latest Guardian workflow run and dispatches the existing `r2-free-tier-guardian.yml` only when no recent/active run protects freshness. The watchdog does not read/write R2, access secrets, alter Guardian logic, or change the Bridge 90-minute freshness policy.
- Existing Guardian workflow and `scripts/r2_free_tier_guard.py` remain unchanged. The existing signed HMAC publication path and Bridge admission checks remain authoritative. Guardian report freshness is targeted with a 65-minute dispatch threshold; recent active runs receive a 25-minute grace period.
- Initial implementation commit: `d3300346912601d386208fc00d9b85da3b4f5963`. Static review and workflow validation are pending; do not claim tests passed until CI evidence exists.
- Separate private-repository documentation branch: `docs/guardian-watchdog-handover-20261209`. Keep private and runner PRs separate.
- Production boundary: no Cloudflare Worker deployment, Bridge deployment, production scan, Supabase mutation, or backup/snapshot operation is authorized by this implementation task. No recovery snapshot may be modified or deleted. Frontend remains frozen; Direct Match/70% unchanged.
- After PR creation and validation, synchronize both handovers with exact PR numbers, commit SHAs, workflow run results, and any limitations. Keep PRs open unless validation justifies merge; no production deployment.

---

# GUARDIAN REFRESHED — BRIDGE ASSESSED — BACKUP VERIFIED — 2026-12-09 22:46 UTC

- Controlled Guardian refresh trigger PR #391 merged to runner `main` at `e2bc7cffa6cea5d0a02c15aa14b3eb4dcbfc5bfb`. The change was one audit comment in the existing Guardian workflow; no runtime logic, credentials, backup objects, or recovery snapshots changed.
- GitHub Actions Guardian run `48423137417` completed successfully. It published the signed report to `career-radar/_guard/latest.json`; Bridge accepted the HMAC signature, validated the account/schema/timestamp and confirmed R2 read-after-write integrity.
- Fresh report: `observed_at=2026-12-09T22:43:03Z`, `admitted=true`, `metrics_complete=true`, `storage_class=standard_only`, `storage_peak_bytes=168654550`, Class A MTD `110`, Class B MTD `294`, `unknown_operations=[]`, `guardian_error=null`, latest storage sample `2026-12-09T22:00:00Z`. Age was 2m50s at the 22:45:52Z verification; strict freshness limit is 90 minutes.
- Bridge deployment assessment: `career-radar-bridge` remains active at version `44edd06f-923b-421f-ab34-6cffaba9a71f`, 100% traffic, deployed `2026-12-09T08:42:24.447865Z`. Current source validates HMAC, checks Guardian limits and enforces the 90-minute freshness window. Guardian publication and Bridge read-after-write succeeded. No Bridge source changes were part of M2–M5 or PR #391; **no Bridge redeployment is necessary**.