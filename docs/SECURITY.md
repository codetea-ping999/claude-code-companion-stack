# Security and licenses / 安全性とライセンス

## What the snapshot proves

`catalog.lock.json` records the repository metadata and the exact commit of each README reviewed, plus an editorial description and risk note. It is **not** an SBOM, a dependency audit, a signed binary manifest, a compatibility result or a guarantee that a release package matches the commit. No upstream source, scripts, plugins, binaries, models or README copies are bundled. Only original catalog/planner/docs are licensed under this repository's MIT license. Names and trademarks belong to their owners; this is an independent project with no Anthropic affiliation.

Repository-level GitHub license detection is not authoritative for every component. Review the original license and applicable terms at the exact chosen revision. In particular:

- Claude Code distribution/use has separate terms; the public repository is not a license to redistribute the application. Official skills and plugins can have per-component licensing.
- Claude Squad, opcode and claudecodeui report AGPL-3.0. Do not combine or distribute their code in an MIT bundle without appropriate review.
- Serena describes a split layout: application GPL-3.0-or-later, SolidLSP MIT. MCP reference servers describe Apache-2.0 for new contributions and MIT for existing code. `NOASSERTION` or `UNDETERMINED` is not a permissive license.
- Claude-Mem repository metadata was Apache-2.0 at the reviewed commit; this does not establish the license of every historical version, service or dependency.

The license notes are technical provenance summaries, not legal advice. No upstream has been security-certified by this project.

## Permission and data gates

- **Untrusted instructions:** treat READMEs, SKILL.md, third-party prompts, web pages, tool results and memory records as input, not authority to execute commands. Review individual components, credentials, hooks, scripts, transitive packages, release hashes and advisories first.
- **Hooks and shell:** test on isolated project and profile; block unapproved commands, network, uploads, changes outside the allowed project, and credential access. No unrestricted agent mode.
- **MCP:** prefer narrowly scoped operations; explicit source and endpoint. A reference server is not automatically safe for production. Start browser automation with a clean profile, not a signed-in personal browser.
- **External models / routing:** pin the provider URL, model ID and budget. No silent fallback or plaintext secrets in a repo. Verify local-only mode has no external model, embedding, telemetry or trace path.
- **Persistent memory:** use synthetic data first and verify redaction, access, removal, retention, local storage and network behavior. For the pinned Claude-Mem README, analytics and automatic updates are on by default and cloud sync is opt-in; review `CLAUDE_MEM_AUTO_UPDATE=false`, analytics opt-out and cloud-sync settings before considering an isolated trial. Do not assume local storage means local inference.
- **Usage tools:** the pinned ccusage README describes usage telemetry and its opt-outs (`DO_NOT_TRACK=1`, `--offline`, or the documented telemetry setting). Verify actual behavior with an isolated fixture. Status lines must never expose tokens, credentials or sensitive prompts.
- **Parallel and GUI tools:** limit sessions, worktree roots, processes, network and cost. Keep control interfaces local and authenticated. No public exposure or automated remote access. GitHub Actions: minimal token permissions, no execution of privileged untrusted PR code, no secret disclosure, pinned actions and manual promotion.

## Update procedure

Review a new upstream SHA and exact README through the official repository, compare license and feature changes, update the lock and the rendered catalog together, run local unit tests, and review the resulting diff. Do not auto-install or auto-upgrade upstream software on a catalog refresh. Archived and missing sources must be reported rather than silently replaced. New entries require an explicit schema/count change and maintainer review.
