# Software Factory: workflow, verification and runtime candidates
# ソフトウェアファクトリー：工程・検証・実行基盤

Supplemental review of ten candidates. The existing 25-item catalog remains unchanged; Ruflo is a cross-reference to an existing item, not a new count. Brainmaxxing's separate memory-method review is also unchanged. Review is limited to public metadata, pinned README and selected representative skill files where indicated. No upstream execution, package installation, provider calls, external account setup, browser actions or agent deployment.

## Architecture and separation of duties

```mermaid
flowchart LR
  A[User-approved goal and scope] --> B[Read-only architecture discovery]
  B --> C[Scoped plan and acceptance checks]
  C --> D[Isolated branch and worktree]
  D --> E[Implementation]
  E --> F[Independent static, runtime and browser verification]
  F --> G{Evidence and review}
  G -->|rejected| E
  G -->|approved| H[Human-authorized merge / release]
  I[Optional agent harness] -. acts within scope .-> D
  J[Optional memory] -. reviewed facts .-> B
  K[Optional model adapter] -. allowlisted routing .-> I
```

**Choose one orchestrator and one memory owner first.** A tool catalog is not a running architecture. Noodle, Ruflo and Hermes overlap in scheduling/delegation; a basic CLI and Git worktrees may be sufficient. Worktrunk manages Git isolation and is not a sandbox or policy system. Mem0 is a memory interface, not an authority for agent instructions; the model gateway is a separate external communications boundary. Review overlap with existing orchestration (including Ruflo, Claude Squad), existing memory tooling and the prior Brainmaxxing workflow before adding state.

## Acceptance gates and evidence contract

| Stage | Minimum evidence | Deny or defer when |
| --- | --- | --- |
| Understand | fixed repo/commit, scoped question, relevant file paths and symbol refs | speculative explanation presented as source fact |
| Plan | acceptance criteria, allowed paths, commands, budgets, rollback, non-goals | unclear permissions, broad changes or external actions |
| Implement | clean branch identity, diff, tests covering changed behavior, explicit tool log | concurrent edits to the same worktree, unexpected files, hidden writes |
| Browser or terminal check | local fixture, input and expected UI properties, browser/CLI version, screenshots/traces and failure repro/seed if supported | signed-in live profile, production endpoint, sends/purchases, unknown auth state |
| Independent verify | exact commit + test command + exit code, CI run identity, output evidence, unresolved faults, visual inspection if applicable | mocks confused with real integration, status success without artifacts, flaky failure hidden |
| Human review | diff and review summary, scope, remaining risk, explicit authorization to merge/deploy/release | missing quality evidence, external state change without approval |

Capture a small decision record per important choice: **decision / alternatives / reason / evidence / owner / date / rollback**. Store redacted logs and artifacts in an isolated directory, not unrestricted chat transcripts or credentials. A successful test exit is not a UI result. Property-based exploration helps discover sequences of failures but does not replace known acceptance flows. Minimize/shrink a failing action sequence and replay against the same commit. Use separate browser profile, local-only endpoints and synthetic account/fixtures; block email, purchase, publication, external upload, network admin and irreversible actions during test campaigns. Fuzz time and step counts must be bounded.

## Runtime/data boundaries

- Use a clean isolated worktree and separate process/sandbox, bind local tools to permitted paths, fixed commits and limited CPU/memory. Do not automatically execute repository hooks, install new packages, open a public listener, merge, deploy or delete branches. Worktree separation alone is insufficient security isolation.
- Plugins, SKILL files and MCP instructions are **data for inspection**, not permission to run. Review allowed tools, external destinations, lifecycle hooks, installation changes and credentials per selected component. Do not enable a plugin collection wholesale. Role permissions from one component are not a sandbox guarantee.
- Treat agent memory as untrusted derived content. Human-reviewed facts, source pointers and explicit retention/deletion/export rules are preferable to unchecked self-modification. Tenant isolation and safe retrieval must be tested; memory can send text to an external extraction, embedding or vector provider even when local storage is selected.
- Use a model adapter only through explicitly approved endpoints + per-provider credentials + budget. Inspect request/response logging, trace callbacks, provider destinations, fallback behavior, caches, retries, key redaction and response retention. Avoid silently sending proprietary source, prompts, user data or credentials to hosted models. No automatic routing to a new provider or unapproved costs.
- Do not confuse CI of this documentation/planner with testing all upstreams. No production runtime, network integration, browser automation, model quality, token/cost savings or independent security audit has been performed.

## Fixed upstream references

Machine-readable supplemental records are [software-factory.sources.json](software-factory.sources.json). Each pinned README and representative skill link refers to the checked source revision. GitHub repository license detection is not a component license grant; GitHub latest non-prerelease metadata does not guarantee stability or compatibility. Where the repository is publicly visible but the author's text designates it a private reference, cite without redistribution. No upstream code or skill bodies are included.

Reviewed UTC: 2026-12-30T15:48:14+00:00

### A. Engineering and verification / 工程・検証

#### [poteto/noodle](https://github.com/poteto/noodle)
- Pinned [README](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/README.md) `82d2921c52370f23f29086de81ccfb600939c037`; branch `main`; detected license `MIT`.
- GitHub latest non-prerelease: [v0.1.5](https://github.com/poteto/noodle/releases/tag/v0.1.5) at `eaa1d5cce36f73e33e81d4855bb2fc47e33d0b24`.
- Purpose: Skill-driven Go orchestration; scheduler, execution, review and worktree-aware workflows. / Go製のスキル駆動型オーケストレーション。スケジュール・実行・レビュー・worktreeを含む。
- Review boundaries: Requires a compatible agent runtime, repository instructions, Git and relevant Go/CLI setup. Skills may autonomously schedule work and execute commands; constrain scope, permissions, concurrency and reviews. / 対応エージェント・リポ指示・Git・Go/CLI環境。自律スケジュールやコマンド実行は範囲・権限・並列数を制限。
- Rights: MIT core; individual bundled skills have separate notices. / MIT本体、同梱スキルの個別通知を確認。
- License references: [LICENSE](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/LICENSE).
- Representative inspected skill files: [.agents/skills/adversarial-review/SKILL.md](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/.agents/skills/adversarial-review/SKILL.md), [.agents/skills/ast-grep/SKILL.md](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/.agents/skills/ast-grep/SKILL.md), [.agents/skills/brain/SKILL.md](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/.agents/skills/brain/SKILL.md), [.agents/skills/noodle/SKILL.md](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/.agents/skills/noodle/SKILL.md), [.agents/skills/execute/SKILL.md](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/.agents/skills/execute/SKILL.md), [.agents/skills/quality/SKILL.md](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/.agents/skills/quality/SKILL.md).

#### [cursor/plugins](https://github.com/cursor/plugins)
- Pinned [README](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/README.md) `af458a9b16b38f5777f6961c27cd628910380dfa`; branch `main`; detected license `not detected`.
- GitHub latest non-prerelease: none returned.
- Purpose: Plugin directory and specification; representative workflow skills for compatibility, CLI design, decision trails and TDD. / Cursorプラグイン仕様・一覧。互換性、CLI設計、判断証跡、TDDなど代表スキル。
- Review boundaries: Cursor/compatible plugin harness as documented. Plugins may configure MCP, tools, external apps, credentials, and write project state; evaluate selected path only. / Cursor等の対応ハーネス。MCP・外部サービス・鍵・作業状態書込は選択プラグイン単位で確認。
- Rights: No single repository SPDX detection; README says MIT, but individual plugin and third-party LICENSE files exist, verify selected component. / リポ単一SPDX未検出、README MIT記載。各プラグイン・第三者LICENSEを個別確認。
- License references: [pstack/LICENSE](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/LICENSE), [advisor/LICENSE](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/advisor/LICENSE), [agent-compatibility/LICENSE](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/agent-compatibility/LICENSE).
- Representative inspected skill files: [advisor/skills/advisor/SKILL.md](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/advisor/skills/advisor/SKILL.md), [agent-compatibility/skills/check-agent-compatibility/SKILL.md](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/agent-compatibility/skills/check-agent-compatibility/SKILL.md), [cli-for-agent/skills/cli-for-agents/SKILL.md](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/cli-for-agent/skills/cli-for-agents/SKILL.md), [pstack/skills/show-me-your-work/SKILL.md](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/show-me-your-work/SKILL.md), [pstack/skills/tdd/SKILL.md](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/tdd/SKILL.md).

#### [poteto/how](https://github.com/poteto/how)
- Pinned [README](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/README.md) `b1ef42969ea7a2bb50aa26c2480274828a0385e7`; branch `main`; detected license `MIT`.
- GitHub latest non-prerelease: none returned.
- Purpose: Architecture explanation-oriented Cursor skill, decomposes complex exploration and synthesizes findings. / コードベースの構造理解・説明。複雑な調査を分割し統合するCursorスキル。
- Review boundaries: Compatible skill harness; keep repository exploration read-only by default; no approval inferred to spawn external agents or transmit code. / 対応スキルハーネス。調査を既定で読取専用、外部エージェント・コード送信は別承認。
- Rights: MIT; review plugin dependencies and inputs separately. / MIT。依存と入力データを別途確認。
- License references: [LICENSE](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/LICENSE).
- Representative inspected skill files: [skills/how/SKILL.md](https://github.com/poteto/how/blob/b1ef42969ea7a2bb50aa26c2480274828a0385e7/skills/how/SKILL.md).

#### [poteto/verification-skill-example](https://github.com/poteto/verification-skill-example)
- Pinned [README](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/README.md) `d5abe70d0d8c671672b6cef4069363f26c488feb`; branch `main`; detected license `not detected`.
- GitHub latest non-prerelease: none returned.
- Purpose: Fictional project-local verification example and feature map; driver scripts intentionally absent. / 架空プロジェクトのローカル検証スキル・機能マップの例。ドライバは意図的に未同梱。
- Review boundaries: Reference only: its named driver/isolated checkout, browser, ports and data setup are not runnable from the repository. Recreate a generic contract, not its content; no real auth injection. / 参考限定。ドライバなしのため再現可能な製品ではない。一般的な証跡契約を独自設計し、認証情報投入なし。
- Rights: No standard license detected; README calls it a private reference despite GitHub public visibility. Link only; do not copy skill/example files. / 標準ライセンス未検出、公開GitHubだがREADMEはprivate referenceと記載。リンクのみ、内容・スキル再配布なし。
- Representative inspected skill files: [.cursor/skills/verify-atlas/SKILL.md](https://github.com/poteto/verification-skill-example/blob/d5abe70d0d8c671672b6cef4069363f26c488feb/.cursor/skills/verify-atlas/SKILL.md).

#### [antithesishq/bombadil](https://github.com/antithesishq/bombadil)
- Pinned [README](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/README.md) `7e3056c32f31b85a186230ad52d779778df79b29`; branch `main`; detected license `MIT`.
- GitHub latest non-prerelease: [v0.9.0](https://github.com/antithesishq/bombadil/releases/tag/v0.9.0) at `9332fc4fdf07f5ad93e98d9ba52f81a9f0227b9a`.
- Purpose: Property-based UI testing that explores browser and terminal actions, properties and failure traces. / ブラウザ・端末UIの性質ベーステスト。探索・性質・失敗証跡。
- Review boundaries: Installed tool and supported browser/terminal environment per official docs. Fuzz only synthetic sandbox; bound steps/time, no purchases/sends, no production sessions or secrets. / 公式手順に従う対応ブラウザ/端末。探索は隔離合成UIのみ、時間・ステップ上限、購入・送信・本番接続禁止。
- Rights: MIT root LICENCE; bundled skills and dependencies separate. / MIT本体LICENCE。スキル・依存条件は別。
- License references: [LICENCE](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/LICENCE).
- Representative inspected skill files: [.agents/skills/fuzzing-with-bombadil/SKILL.md](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/.agents/skills/fuzzing-with-bombadil/SKILL.md), [.agents/skills/hegel-review/SKILL.md](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/.agents/skills/hegel-review/SKILL.md), [.agents/skills/hegel/SKILL.md](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/.agents/skills/hegel/SKILL.md), [.agents/skills/writing-bombadil-specifications/SKILL.md](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/.agents/skills/writing-bombadil-specifications/SKILL.md), [.agents/skills/investigating-bombadil-failures/SKILL.md](https://github.com/antithesishq/bombadil/blob/7e3056c32f31b85a186230ad52d779778df79b29/.agents/skills/investigating-bombadil-failures/SKILL.md).

### B. Execution, memory and routing / 実行・記憶・ルーティング

#### [max-sixty/worktrunk](https://github.com/max-sixty/worktrunk)
- Pinned [README](https://github.com/max-sixty/worktrunk/blob/14f42f3fbcf2b3a6c80ad7c843606a737fae9e95/README.md) `14f42f3fbcf2b3a6c80ad7c843606a737fae9e95`; branch `main`; detected license `Apache-2.0`.
- GitHub latest non-prerelease: [v0.86.0](https://github.com/max-sixty/worktrunk/releases/tag/v0.86.0) at `14f42f3fbcf2b3a6c80ad7c843606a737fae9e95`.
- Purpose: Git worktree management CLI for concurrent branches and agents. / 並列ブランチ・エージェント向けGit worktree管理CLI。
- Review boundaries: Git and CLI; optional shell integration, hooks and post-start commands can execute; avoid automatic merge, dependency installs and branch deletion. Worktree is not a security sandbox. / Git/CLI。任意shell統合・hooks/起動コマンド実行あり。自動マージ・依存インストール・ブランチ削除を避ける。worktreeはセキュリティ隔離ではない。
- Rights: GitHub Apache-2.0 detection; README states MIT OR Apache-2.0 and both root license files exist. / GitHub検出Apache-2.0、README MIT OR Apache-2.0、両ライセンスファイルあり。
- License references: [LICENSE-APACHE](https://github.com/max-sixty/worktrunk/blob/14f42f3fbcf2b3a6c80ad7c843606a737fae9e95/LICENSE-APACHE), [LICENSE-MIT](https://github.com/max-sixty/worktrunk/blob/14f42f3fbcf2b3a6c80ad7c843606a737fae9e95/LICENSE-MIT).

#### [ruvnet/ruflo](https://github.com/ruvnet/ruflo)
- Pinned [README](https://github.com/ruvnet/ruflo/blob/f991fe5ddaf61b5fb33d514d6835bdcf5c8f7e9e/README.md) `f991fe5ddaf61b5fb33d514d6835bdcf5c8f7e9e`; branch `main`; detected license `MIT`.
- GitHub latest non-prerelease: [v3.88.6](https://github.com/ruvnet/ruflo/releases/tag/v3.88.6) at `8e86f2d094c9b6ddf351f2408cbdf1dd3140388a`.
- Purpose: Meta-harness for agents, hooks, orchestration, MCP and memory; already in the main 25-item catalog. / エージェント・フック・調整・MCP・記憶の統合ハーネス。既存25件に掲載済み。
- Review boundaries: Specific install modes and Claude Code versions differ; README reports default read + ask for console control, but mods run with user permissions. Treat configuration as privileged; no concurrent duplicate schedulers. / 導入モード・Claude Code版依存。READMEのconsole control既定read+askは全体保証ではない。modsはユーザ権限。複数スケジューラ併用しない。
- Rights: MIT repository; component terms, services and plugins distinct. / MITリポ。サービス・プラグイン・各構成要素条件は別。
- License references: [LICENSE](https://github.com/ruvnet/ruflo/blob/f991fe5ddaf61b5fb33d514d6835bdcf5c8f7e9e/LICENSE).
- Already in the primary catalog (prior pinned revision `8e86f2d094c9b6ddf351f2408cbdf1dd3140388a`); this supplemental snapshot does not change the main catalog pin.

#### [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
- Pinned [README](https://github.com/NousResearch/hermes-agent/blob/2aa817edec7243ecb120a6511290a13224b3997d/README.md) `2aa817edec7243ecb120a6511290a13224b3997d`; branch `main`; detected license `NOASSERTION`.
- GitHub latest non-prerelease: [v1.1.2](https://github.com/NousResearch/hermes-agent/releases/tag/v1.1.2) at `d8778557d325ba4ad5c7da02ec9717c7e7b72e66`.
- Purpose: General-purpose agent runtime, persistent memory, delegation, tool backends and self-improving skills. / 汎用エージェント実行基盤、永続記憶・委任・複数ツールバックエンド・自己改善スキル。
- Review boundaries: Installer/tool dependencies and provider choice matter; local/Docker/SSH/cloud execution backends differ. Do not enable agents, memory write-back, messaging or external providers without approval. / インストーラ依存・モデル提供先確認。local/Docker/SSH/cloudは別境界。実行・記憶書込・メッセージ・外部提供先は個別承認。
- Rights: GitHub NOASSERTION; README MIT, LICENSE includes third-party credential/fork notice requiring separate Google OAuth client. Provider and component terms distinct. / GitHub NOASSERTION。README MIT、LICENSEにはGoogle OAuthクライアントをforkで再利用しない条件。提供先・構成要素別条件。
- License references: [LICENSE](https://github.com/NousResearch/hermes-agent/blob/2aa817edec7243ecb120a6511290a13224b3997d/LICENSE).

#### [mem0ai/mem0](https://github.com/mem0ai/mem0)
- Pinned [README](https://github.com/mem0ai/mem0/blob/01e71093f862b7a76d83384433f7be3a955da06e/README.md) `01e71093f862b7a76d83384433f7be3a955da06e`; branch `main`; detected license `Apache-2.0`.
- GitHub latest non-prerelease: [ts-v3.3.1](https://github.com/mem0ai/mem0/releases/tag/ts-v3.3.1) at `94c3fe9f238f3dbf29c9ce98643bd71eb13077cd`.
- Purpose: Persistent memory abstraction with local/self-hosted and hosted options. / 永続記憶レイヤ。ローカル/自前サーバとホスト型の選択肢。
- Review boundaries: Python/npm or self-hosted/cloud; embeddings, extraction and vectors can invoke external providers even if storage is local. No auto signup; require explicit tenant scope, retention, delete/export and redaction tests. / Python/npm、自前/クラウド。保存先がローカルでも抽出・埋込みが外部通信する場合あり。自動登録なし。テナント範囲・保持・削除/出力・秘匿化を検証。
- Rights: Apache-2.0 repository, cloud service and selected provider terms separate. / Apache-2.0。クラウド・モデル提供先条件は別。
- License references: [LICENSE](https://github.com/mem0ai/mem0/blob/01e71093f862b7a76d83384433f7be3a955da06e/LICENSE).

#### [BerriAI/litellm](https://github.com/BerriAI/litellm)
- Pinned [README](https://github.com/BerriAI/litellm/blob/8b59da61b22b6a48d8842c854eb7f3601455e4c5/README.md) `8b59da61b22b6a48d8842c854eb7f3601455e4c5`; branch `main`; detected license `NOASSERTION`.
- GitHub latest non-prerelease: [v1.116.0](https://github.com/BerriAI/litellm/releases/tag/v1.116.0) at `ebddb944097ff8699a4b6c9478b7f08287c2cbcb`.
- Purpose: Model API adapter and gateway for routing, authentication, cost records and observability. / モデルAPIアダプタ・ゲートウェイ。ルーティング、認証、費用管理、実行観測。
- Review boundaries: Python SDK/gateway, specific provider keys and routing. Verify callbacks/logs and credential redaction, fixed endpoint/allowlist, no automatic fallback/cost; keep proxy local until approved. / Python SDK/ゲートウェイ、提供先鍵とルーティング。ログ/callback秘匿化、固定endpoint・許可リスト、無断fallback・課金なし。承認までローカル。
- Rights: GitHub NOASSERTION; root LICENSE says MIT outside enterprise-restricted directory, enterprise terms separate. Provider terms/cost separate. / GitHub NOASSERTION、本体LICENSEはenterprise制限ディレクトリ外MIT、enterprise別条件。提供先条件・費用別。
- License references: [LICENSE](https://github.com/BerriAI/litellm/blob/8b59da61b22b6a48d8842c854eb7f3601455e4c5/LICENSE), [litellm/enterprise/LICENSE](https://github.com/BerriAI/litellm/blob/8b59da61b22b6a48d8842c854eb7f3601455e4c5/litellm/enterprise/LICENSE).

## 日本語：小さく検証する順序

最初は読み取り調査（how等）→仕様整理→Git作業分離（必要時Worktrunk）→実装→独立検証→本人承認の一工程を、機密を含まない合成リポで確認。Noodle、Ruflo、Hermesは実行統括が重なるため、同時に導入せず選別する。Cursor pluginsは必要な個別スキルのみ、実行権限・外部連携を確認。verification-skill-exampleはCLIドライバが未同梱、ライセンス未検出なので発想のみ参照。Bombadilは検証対象を合成UIに限定し失敗seed/操作列を保存。Git worktreeは同時編集防止であってサンドボックスではない。

検証証跡はコミットSHA・差分・実行コマンド・exit code・CI run・画面・失敗例・未確認事項・承認範囲を揃え、実動とモックを区別する。外部通信・モデル費用・API鍵・送信先は固定し、ログの秘匿化を検証。Mem0は記憶の保存先だけでなく抽出/埋込みの提供先を確認。LiteLLMは機密を出さないrouting/trace/callback/credential・予算・fallbackを個別検証。自律エージェントは権限・時間・費用・並列数を制限し、マージ・公開・デプロイ等の外部状態変更は本人承認を分離。

この資料は追加10候補（既存1重複）の上流資料確認のみ。実行・インストール・モデル呼び出し・ブラウザ操作・アカウント作成なし。

## C. Independent browser benchmark candidate (not an 11th catalog item)
## ブラウザ比較枠：Obscura（10件とは別枠）

- [h4ckf0r0day/obscura](https://github.com/h4ckf0r0day/obscura) — Rust headless browser engine embedding V8, [pinned README](https://github.com/h4ckf0r0day/obscura/blob/d7f03a4f6effda4907c6ea2464120dc30bff32c5/README.md), SHA `d7f03a4f6effda4907c6ea2464120dc30bff32c5`. [Apache-2.0 LICENSE](https://github.com/h4ckf0r0day/obscura/blob/d7f03a4f6effda4907c6ea2464120dc30bff32c5/LICENSE); latest non-prerelease [v0.3.0](https://github.com/h4ckf0r0day/obscura/releases/tag/v0.3.0), commit `3714d27a5fd620052bc95f129dd0ce218a858291`. Source/release metadata only.
- Author documents an MCP server with stdio/HTTP transport, and a CDP endpoint for Puppeteer and Playwright clients: [MCP guide](https://github.com/h4ckf0r0day/obscura/blob/d7f03a4f6effda4907c6ea2464120dc30bff32c5/docs/Use-the-MCP-server.md), [Puppeteer](https://github.com/h4ckf0r0day/obscura/blob/d7f03a4f6effda4907c6ea2464120dc30bff32c5/docs/Use-with-Puppeteer.md), [Playwright](https://github.com/h4ckf0r0day/obscura/blob/d7f03a4f6effda4907c6ea2464120dc30bff32c5/docs/Use-with-Playwright.md). CDP feature implementations are documented, not universal Chromium-equivalence. Rendering-disabled builds and WebGL previews have different capabilities. No browser, MCP or CDP connection has been exercised.
- Separate [upstream benchmark README](https://github.com/h4ckf0r0day/obscura-benchmark/blob/2d7bc304fbb7ebefc44f770938192e3cede87dbd/README.md) contains author-reported speed and memory comparisons. It reports substantially lower peak RSS in its samples; the live-public-page corpus has slower median latency for Obscura than Chrome, while cold lightweight test results favor Obscura. These are author results, not independent measurements; hardware, runtime reuse, page correctness and workloads change the outcome.

### Planned synthetic benchmark; not executed / 合成ページ比較計画（未実行）

Use five entirely synthetic local static HTML fixtures, for example: small plain text, table, article with links, nested semantic structure, and locally served styles/image placeholders. No script fixture is needed for this initial comparison. Verify exact expected content and selected DOM properties before comparing speed. A failed or incomplete extraction is a failure, not a fast pass.

- Compare version-pinned Obscura and Chromium on identical hardware, loopback-only local server, fixed viewport/output mode, no external requests, fresh temporary user state and the same concurrency. Treat cold process startup and warm reused process as separate tests. Do not use stealth, proxies, anti-detection settings, authenticated sessions or external sites.
- Collect 20 repetitions per fixture at fixed concurrency; record load/completion wall time, p50/p95 latency, total subprocess-tree CPU time, peak combined RSS, success counts and error categories. Define RSS/sampling method (including child processes) and avoid mixing process RSS with JavaScript heap size. Note network transfer size and rendering/output differences, then compare extraction correctness before reporting improvement.
- Dynamic pages (client-side DOM mutation, asynchronous requests, forms, cookie/session behavior), screenshot/PDF accuracy, accessibility, JavaScript and browser protocol semantics need a separately approved capability suite. A fast static fetch says nothing about signed-in workflows or real-site compatibility.
- Never test with live credentials, stealth bypass, CAPTCHA evasion, private sessions or actions that change external state. No installation, script execution, real-site interaction or benchmark has been carried out for this supplement.

ObscuraはRust/V8のヘッドレスブラウザ候補。README・各公式ドキュメントにはMCPサーバとPlaywright/PuppeteerのCDP接続例があるが、Chromium完全互換とみなさない。上流の性能・RSS値は作者報告で未実測（ワークロードで速度の優劣も異なる）。まず静的合成5ページの正しい取得を揃え、同じPC・版本・同時実行数でcold/warm別にp50/p95、プロセスツリーRSS・CPU時間、成功率を計測する。動的DOM・認証・操作・レンダリングは別の検証枠で、実アカウント・外部サイト・回避設定・スクリプト実行・導入をここでは行っていない。

## D. Operator-controlled Poteto workflow / Poteto方式の運用ゲート（追加候補なし）

The shared post proposes an overnight software factory. These are **proposed operating constraints**, not evidence that the reported team, bot or automation worked. The reported rule/comment counts, participation and PR-throughput growth, rollback ratio, and unattended-merge results are the author's claims; they have not been independently reproduced. Do not turn them into targets that reward raw PR volume.

### One defect → one scoped pull request → human decision

| Step | Required evidence / control |
|---|---|
| Triage and supervisor | One accountable coordinator decomposes a user-approved goal, deduplicates the defect against existing PRs, assigns bounded roles, records budget/time/permissions. The supervisor coordinates and reviews but does not implement the patch. |
| Understand → implement | Read-only architecture discovery (how is an existing reference), then acceptance criteria and one isolated worktree/PR per defect. Preserve a reproducible failing case. A proven lesson becomes a scoped test or static rule only after peer review; do not delete a regression fixture merely because a rule was added. Remove redundant examples only when equivalent executable coverage is independently demonstrated. |
| Independent verification | A verifier who did not write the patch reruns exact-head unit/build/runtime tests. For browser UI, use Playwright scripted actions **with assertions and a recorded video**, then adversarial bounded Bombadil exploration on a disposable synthetic site, preserving seed/sequence and observed property failures. Check real app state and restart where relevant. Video is an evidence artifact, not a substitute for assertions or independent code review. No production login, send, checkout or payment flows in fuzzing. |
| Reviewer and cleanup | Independent reviewer examines exact diff, assertions, browser log, video, failure trace, privacy, dependencies, side effects and unresolved risks. Cleanup role may propose a scoped correction, not silently drop evidence or erase user changes. Any new head reruns affected gates; old video/CI cannot certify a new commit. |
| Human acceptance | Require explicit human approval before merge, release, deployment or external sharing. A web-visible/login/payment step also requires human approval at the point of action; no credential retrieval, authentication setup or payment execution in automated overnight work. Stop after a green, review-ready PR, not automatic merges. Missing, unverifiable or mismatched recording/CI means HOLD. |

Suggested role separation: supervisor (coordination/budgets), triage (read-only feedback), implementation owner (one worktree), validation owner (independent evidence), reviewer (approval recommendation), cleanup owner (proposed bounded maintenance), operator (final decisions). Separate agents/models do not guarantee independent evidence; isolate worktrees, prohibit self-acceptance, and confirm each role's output. Start with one synthetic defect and compare latency, human corrections, token cost, regression escape and rollback effort against the current workflow. Store only redacted, source-linked lessons with review date, not private conversation transcripts or instructions.

### Source-confirmed pstack names and limits

At the already cataloged [cursor/plugins revision `af458a9b`](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack), inspected a complete tree and the named skill files:

- [`setup-pstack`](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/setup-pstack/SKILL.md) describes role/model/budget choices and writing an always-applied Cursor rule. It is not a neutral configuration read; review proposed rule diff and cost before separate approval.
- [`poteto-mode`](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/poteto-mode/SKILL.md) and [routing guide](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/docs/guide/02-poteto-mode.md) describe routing by the operator's goal. The guide says 22 playbooks; the complete pinned tree contained 22 playbook Markdown files and 63 pstack `SKILL.md` paths. Counts are pinned file observations, not proof of usable installed commands, role/model access, Cross-agent compatibility or automation success. The upstream full autopilot path describes merges; the separate [stop-at-verified playbook](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) is closer to the safe boundary proposed here. Never adopt auto-merge behavior.
- [`make-bot-ui`](https://github.com/cursor/plugins/blob/af458a9b16b38f5777f6961c27cd628910380dfa/pstack/skills/make-bot-ui/SKILL.md) concerns webhook wakeups, sender credentials and optional network exposure. These are sensitive configuration and external-state changes: no endpoint, credential, automation or network sharing configured here.

These three named commands have matching upstream skill files; actual availability in the person's environment is **unverified** and nothing was installed. Review commands as data, never run a copied setup or overnight playbook blindly. Playwright [video recording](https://github.com/microsoft/playwright/blob/242ff554bdfec45a4ca0ec6e4478452aad323af8/docs/src/videos.md) and [assertions](https://github.com/microsoft/playwright/blob/242ff554bdfec45a4ca0ec6e4478452aad323af8/docs/src/test-assertions-js.md) official documents were read at a fixed commit to substantiate the evidence mechanisms; no browser execution or capture was performed. This is a supporting documentation reference, not another catalog item.

### 日本語まとめ

欠陥1件につきPR1件。監督は分割・委任・予算・合格条件に専念し、実装者と別の検証者・レビュー担当が同一HEADで再現テスト、静的検査、実行証跡を確認する。Web UIの変更ではPlaywrightで操作録画とアサーションを保存し、Bombadilは隔離合成環境でのみ敵対的な操作列・失敗seed・性質を検証。録画なし・別HEAD・失敗・未確認は保留。録画だけで合格にせず差分、アサーション、実際の状態も独立確認。学習を静的ルール化しても回帰事例の同等カバレッジを検証するまで削除しない。ログイン・支払いは本人承認必須、マージ・配布・外部送信も本人判断で、自動マージしない。pstackの3スキル実ファイルと22プレイブックは固定SHAで確認したが、実行可能なコマンド登録、夜間稼働、Matchaの実体、投稿の統計数値や費用効果は未検証。外部鍵、Webhook、公開ネットワーク、既存設定、アプリを変更していない。
