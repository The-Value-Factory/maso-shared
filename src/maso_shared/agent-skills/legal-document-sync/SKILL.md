# Legal document sync

This is a generic LLM workflow. It is intentionally not a Codex skill: Claude,
Cursor, and other agents can follow it from the repository instructions that
link here.

## When to use

Use this workflow for any change to a Maso or Boulesclub privacy policy, terms
and conditions, DPA, legal version, effective date, legal translation, or legal
acceptance text.

## Required workflow

1. Treat `maso-shared/src/maso_shared/legal/manifest.json` and the files it
   references as the source of truth. Do not edit a generated consumer copy
   first.
2. Run a read-only preflight from the workspace root:

   ```bash
   python -m maso_shared.legal_sync --source ./maso-shared --workspace . --all-consumers --check
   ```

3. Make the requested legal change in the shared source, including every
   affected locale and the version/effective-date metadata. Never invent legal
   wording; preserve approved wording unless the request explicitly changes it.
4. Run the all-consumer sync:

   ```bash
   python -m maso_shared.legal_sync --source ./maso-shared --workspace . --all-consumers --sync
   ```

   The command must be allowed to visit every affected consumer. Do not stop
   after the first successful repository.
5. Run the check command again. A non-zero result means the work is incomplete.
   Inspect the report and fix or clearly report every failed or unavailable
   required consumer.
6. Inspect `git diff --check` and each consumer's diff. Preserve unrelated
   changes. Run the affected consumer validation suites before reporting done.

## Enforcement rules

- The manifest is the dependency graph. If a document lists a consumer, that
  consumer must be attempted on every sync.
- A missing required consumer, missing source, failed write, or post-sync drift
  is an error; never silently skip it.
- Do not claim synchronization completed from a partial run.
- Maso Order and Boulesclub remain separate applications and data boundaries;
  sharing legal source files does not authorize sharing tenants, databases,
  authentication, billing, or runtime models.
- The source and generated copies must retain the exact version and effective
  date. Legal text changes require a deliberate version change where applicable.
