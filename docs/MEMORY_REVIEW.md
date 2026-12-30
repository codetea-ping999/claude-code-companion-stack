# Brainmaxxing: separate memory and learning-method review

## Evidence / 確認根拠

- Upstream: [poteto/brainmaxxing](https://github.com/poteto/brainmaxxing), branch main.
- Inspected commit: `ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc` (2026-12-30 UTC).
- Code-license metadata: MIT, [LICENSE](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/LICENSE); no latest stable GitHub release returned by the API.
- Sources read at the exact revision: [README](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/README.md), [CLAUDE.md](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/CLAUDE.md), [project hook settings](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/settings.json), six skill files and selected hooks/extraction scripts below.
- Status: documentation and source-text inspection only. Nothing installed, no hooks executed, no code from upstream copied, no live logs or memory read. This is a **separate candidate note**: the original 25-item reviewed catalog, commands, generated tables and tests stay unchanged.

## Why it belongs here

Brainmaxxing offers a project-level Markdown/Obsidian vault and skills that
capture or refine knowledge. It belongs beside knowledge, persistent memory
and review workflows (e.g. Claude-Mem in the existing catalog), not as a mandatory
additional stack component. It overlaps with memory recording, planning,
review and self-correction; choose one method per problem and compare to the
existing baseline. This is not a benchmarked alternative or an integration.

The README targets **Claude Code**. The skill directory uses `.agents/skills/`,
but the shipped hooks, session-history layout, Task/Team operations and
configuration refer to Claude Code. Obsidian is an optional human-facing vault
viewer. Codex, other agents, native Windows, macOS and Linux hook behavior
are not established by this review. Shell scripts include assumptions about
Bash/sh, sed, grep and find; the extraction script uses Python 3. Review the
harness and shell behavior independently instead of treating the folder layout
as proof of portability.

| Upstream skill (pinned source) | Intended role | Main boundary |
|---|---|---|
| [brain](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/brain/SKILL.md) | Maintain indexed Markdown memory | Writes, merges and deletions; review actual note/links |
| [reflect](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/reflect/SKILL.md) | Record learnings from session/corrections | Can edit memory, skill definitions and structural checks; propose diff only |
| [ruminate](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/ruminate/SKILL.md) | Mine historical conversations | Past private JSONL, extracts, parallel analysis, user quotes; keep off by default |
| [meditate](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/meditate/SKILL.md) | Audit vault and evolve instructions | Reads snapshots/auto-memory, may alter or delete notes, skills and CLAUDE.md before user diff review |
| [plan](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/plan/SKILL.md) | Phased plan grounded in principles | Writes plans; describes subagents and optional skill installation; do not grant that automatically |
| [review](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/review/SKILL.md) | Principle-grounded review | Upstream says no implementation; evaluate report evidence rather than self-approval |

## Privacy and write boundaries

- [Startup hook](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/hooks/inject-brain.sh) emits the vault index into context; [post-tool hook](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.claude/hooks/auto-index-brain.sh) enumerates Markdown and can rewrite the root index. These are executable hooks, not inert docs.
- [History extractor](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/ruminate/scripts/extract-conversations.py) processes files in a supplied project history directory, creates extracted user/assistant text files and batch manifests. It filters some text and truncates but does not establish secret/PII redaction; it is not a consent check. The skill then routes batches to analysis agents. Private prompts, code, corrections and quotes may be surfaced to a service even if files stay on disk.
- [Snapshot script](https://github.com/poteto/brainmaxxing/blob/ec4d8e43dee639d6f5d94aed3ca16af7b298ecfc/.agents/skills/meditate/scripts/snapshot.sh) concatenates Markdown into a chosen output path; it does not promise redaction. The skill mentions auto-memory and temporary snapshots, which may retain sensitive text. Do not use real histories, broad home-directory access, or shared temporary destinations in evaluations. Never let memory records become authoritative permission to run arbitrary commands.
- Upstream installation instructions merge project config/hooks and append to CLAUDE.md. Do not apply them on a live project. Reflection may directly edit skills and meditate may directly apply changes including removals; prior permission to evaluate is **not** permission to write, delete, install, alter future behavior, or send data externally. Human review and explicit approval precede any individual change, including index rewrites and stale-memory cleanup.
- Local storage is not necessarily local-agent inference. Record exact provider, model, data destination and retention; do not transmit real history without permission. Check generated files, gitignore/access and backups; avoid committing vault entries, raw prompts, credentials, user quotes or private context.

## Proposed isolated A/B evaluation (not performed)

1. Baseline: use a disposable scratch project with a small synthetic faux memory
   vault from invented data, including duplicate notes, explicit dates, a
   contradicted note and a fake canary. No real session history or account data.
2. Candidate: review the exact revision, dependencies and shell assumptions,
   turn off auto-hooks/history mining, restrict reads/writes to that test vault.
   Test a proposal-only reflect pass against the same task as baseline.
3. Measure: accurate recall of synthetic facts, false-memory rate, source
   attribution, redundant entries, contradictions, token/time cost and
   unexpected write count. Require zero proposals to retain the fake canary.
4. Test proposed pruning, broken links and rollback using synthetic files,
   showing exact before/after diff and classification. A rejected change must
   leave files byte-identical. Do not test deletion against actual notes.
5. Allow optional hook evaluation only after independent source review;
   capture exact invocation and prove sandbox boundaries, no external data
   transfer, no root/index writes outside scope, and no hidden persistent changes.
   Compare with and without the candidate. Activate only if measured benefit
   exceeds overhead, and only after the user approves individual changes.

### 日本語まとめ

- 既存25件の中の記憶・レビュー領域に近い **追加候補の資料**。一覧・CLIの25件は変更しない。
- Markdown/Obsidian形式のプロジェクト内記憶に、振り返り・過去履歴分析・監査／整理・計画・レビューを組み合わせる。
- 上流はClaude Code向け。Codex等への互換性・各OSでの動作・安全性は未検証。hooks設定、履歴形式、サブエージェント機能の依存を確認する。
- 特に履歴分析は過去の個人会話、ソース、秘密情報、ユーザー発言を抽出する可能性があるため、実履歴を無断で読み取り・送信しない。
- 一部スキルは記憶やSKILL.md、CLAUDE.mdの書換・削除を直接適用する設計。提案・差分表示・人間の個別承認・ロールバックを先に置き、無断で記憶削除・自己改変を行わない。
- 隔離した架空データで想起精度・誤記憶・トークン・時間・意図しない書換を比較し、有効性を実測してから判断。今回の導入・スクリプト実行・実履歴の閲覧・記憶変更はゼロ。
