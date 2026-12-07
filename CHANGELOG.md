# Changelog

Upstream E2B changes are in `CHANGELOG-E2B.md`.

## 0.1.0a5 (2026-12-06)

- Generated from E2B Python SDK 2.64.0 (commit `607e4a6d6fca`, was 2.62.0), see `UPSTREAM.md`
  and `CHANGELOG-E2B.md`. Dependencies and their ranges are unchanged (the same as upstream's).
- `files.read` downloads over HTTP/1.1 regardless of `http_version`, which fixes random failures
  for files over about 500 KB (2.62.1); template builds hash `copy()` files in 1 MB chunks.
- `pause(strict=True)` refuses a pause while the sandbox's guest agent does not respond; sandbox
  info has `envd_unresponsive_at_pause` (2.63.0).
- Resizable templates (`max_cpu_count` at build, `cpu_count` per sandbox), a `shell` option for
  `commands.run`, an `Authorization` header in `api_headers` in place of an API key (upstream
  OAuth support; BoxFab uses API keys via `BOXFAB_API_KEY`), and `Template.list()` /
  `Template.delete()` (2.64.0).
- `boxfab-code-interpreter`: docstrings of `Result`, `Logs` and `OutputMessage` regenerated from
  `e2b-code-interpreter` 2.11.10 (no code change; no new release needed). `boxfab-desktop`:
  unchanged.
- Verified live against `us-west.boxfab.dev`: `integration/test_live.py` (13/13) plus
  `Template.list()`, `commands.run` (`shell`, `retain_output=False`), 1 MiB streaming `files.write`
  and HTTP/1.1 `files.read` (`bytes` and `stream`), and `pause(strict=True)` / resume. Not
  live-tested here: `Template.delete()`, resizable template builds (`max_cpu_count` / `cpu_count`),
  and `on_resume="reboot"`.

## 0.1.0a4 (2026-11-16)

- Default domain `us-west.boxfab.dev`: BoxFab's first region. `boxfab.io` (the previous default)
  does not serve the API, so 0.1.0a3 and older need `BOXFAB_DOMAIN=us-west.boxfab.dev`.
  `boxfab-desktop` and `boxfab-code-interpreter` 0.1.0a2 follow in their own releases.
- Dashboard links point to `https://dashboard.us-west.boxfab.io`, docs links to
  `https://boxfab.io/docs`.
- New package `boxfab-code-interpreter` in `code-interpreter/` (Jupyter-style code execution),
  generated in the same sync run as `boxfab`; released separately with `code-interpreter-v*` tags
  through `publish-code-interpreter.yml`. CI job `code-interpreter`; live tests job
  `live-code-interpreter`.
- New package `boxfab-desktop` in `desktop/` (virtual Linux desktop for computer-use agents),
  generated in the same sync run as `boxfab`; released separately with `desktop-v*` tags through
  `publish-desktop.yml`. CI job `desktop`; live tests job `live-desktop`.
- README: the "Using the E2B SDKs and CLI" paragraph lists the E2B versions tested against
  BoxFab (Python, JavaScript, CLI) and notes that `e2b auth login` signs in to E2B's service.

## 0.1.0a3 (2026-11-13)

- One `LICENSE` file: the MIT text with the upstream copyright line (FOUNDRYLABS, INC.) and
  ContextFab's; `LICENSE-E2B` is merged into it.
- README: "Under the hood" section (Firecracker, the E2B open-source infrastructure and SDK, and how
  to use the E2B SDKs with BoxFab).
- Live tests also run the suite with the E2B SDK (`e2b` 2.62.0) against BoxFab (`live.yml`, job
  `live-e2b`).
- Releases 0.1.0a1 and 0.1.0a2 have no git tags in this repository; their code is at commits
  `908b46d` and `3110a4c`.

## 0.1.0a2 (2026-11-03)

- Default domain `boxfab.io` (was `sandd.contextfab.io`, which keeps working until it is retired);
  the missing-key message points to `https://dashboard.boxfab.io`.
- Docstrings and comments name BoxFab instead of E2B; documentation links point to
  `https://boxfab.dev/docs`.
- README and package metadata shortened; the upstream credit (E2B Python SDK, MIT) is in the
  README's License section, `LICENSE` and `UPSTREAM.md`.

## 0.1.0a1 (2026-11-01)

- First alpha, generated from E2B Python SDK 2.62.0 (commit `3a904178b2f1`), see `UPSTREAM.md`.
- Distribution and import name `boxfab`; client class `BoxFab` (`E2B` kept as an alias).
- Configuration only through `BOXFAB_*` environment variables (`BOXFAB_API_KEY`,
  `BOXFAB_DOMAIN`, ...); `E2B_*` variables are not read.
- Default domain `sandd.contextfab.io` (BoxFab's current deployment).
- Release pipeline: Trusted Publishing from GitHub Releases, CI on the exact release commit,
  distribution checks (`scripts/check_dist.py`); see `RELEASING.md`.
