# AI Handover — Career Radar Runner

## Pre-change checkpoint — 2026-12-07

- Repository: `happytiswis-sudo/engineering-career-radar-runner`
- Protected baseline: `main` at `b83c2c4e5400e1d5a225af5320dcec809695b19b`
- Working branch: `fix/r2-guardian-url-and-safe-degradation`
- Production baseline: Actions run #46 / `47785069191`; do not rerun or mutate its archived evidence.
- No existing AI handover file was present on the inspected main tree; this file establishes the runner handover without changing main.

## Verified findings

1. Cloudflare account Workers subdomain is `happytiswis`; Worker script `career-radar-bridge` is deployed. Canonical workers.dev host is therefore `career-radar-bridge.happytiswis.workers.dev`.
2. The first Guardian step in `.github/workflows/production-scan.yml` falls back to the misspelled host `career-radar-bridge.happytis.workers.dev` (missing `wis`). This explains the run #46 Guardian `URLError` when the optional variable is unset.
3. A later Guardian/archive step already uses the correct `happytiswis` hostname, so defaults are inconsistent.
4. Run #46 scanner and private persistence completed; R2 scan archive was stored and SHA-256 read-back verified; Supabase shortlist persistence was verified. Guardian report publication failed before archive-state restore.
5. Guardian admission must remain fail-closed: a missing/unpublished/invalid report must never permit R2 reads or writes. A Guardian failure should be a warning/degraded subsystem, not a false scanner failure.
6. R2 bridge endpoint is `POST /archives/guardian`; Worker validates report schema/account/time/HMAC and stores it in R2. Do not change or delete recovery snapshots or existing R2 archive objects.

## Planned runner changes

- Correct the first Guardian fallback URL to the canonical workers.dev hostname.
- Ensure Guardian publication failures explicitly write `r2_write_admitted=false` and a bounded status output, emit a GitHub warning (not a misleading scanner error), and preserve fail-closed behavior.
- Ensure Guardian refresh steps cannot convert an otherwise persisted scan into a failed scan; gate every R2 operation on explicit `r2_write_admitted == true`.
- Add regression tests for URL consistency, publication URLError, denied admission, output values and warning-safe degradation.
- Keep all changes on this branch, validate with runner regression tests, open a reviewed PR, and do not deploy production as part of code validation.

## Safety / release rules

- Never modify `main` directly.
- Never overwrite/delete verified recovery snapshots.
- No production deploy or public Hugging Face publication during tests.
- Do not expose secrets, CV content, private job details, or raw request headers in logs.
- Update this handover after implementation, tests, PR, merge, and any deployment.
