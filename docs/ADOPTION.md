# Adoption experiments / 導入実験

This catalog is a decision aid, not a plugin marketplace or a combined distribution. An upstream commit is a documentation evidence anchor, not necessarily the same revision used by its release package. Before running anything, independently verify the package/version, integrity, dependency advisories and relevant terms. No tool was installed in preparing this index.

## Minimum viable experiment / 最小実験

1. Start from a disposable repository with synthetic data, a known failing test, an approved model and a fixed task budget. Record the current Claude Code version, model, OS, elapsed time, API usage/cost estimate, diff, test results and manual interventions. Do not use live credentials or personal/company files.
2. Run the identical task with the **unmodified baseline**, then a single candidate. Repeat at least three times in fresh worktrees with matched inputs. For a hook or MCP tool, first inspect its real invocation and permission boundaries. Deliberately test a denied operation; no bypass is acceptable.
3. Compare completion rate, regressions, unauthorized writes, elapsed time, token usage, external requests, and time spent by the human. A more complex stack is not progress unless it improves a measured outcome.
4. Retain only the candidate that adds value, with an explicit rollback plan. Expand the architecture one component at a time. Production and publishing are separate authorizations.

| Candidate | Same-task test | Acceptance gate |
| --- | --- | --- |
| Spec Kit versus Superpowers/SuperClaude | Small feature with ambiguous requirements | No missed acceptance criteria; baseline tests pass; less manual correction |
| TDD Guard | Attempt implementation before the failing test, then a legitimate fix | Policy blocks the first action and allows the intended workflow without broad permission changes |
| Context7 / Serena / Playwright MCP | Library version lookup, symbol location, local synthetic UI | Correct version/symbol/actual UI result; bounded project and network access; no live account |
| Claude Squad or Ruflo | Two independent small changes | Distinct worktrees, no accidental merge/push, explicit concurrency limit, measured time/cost |
| Claude-Mem | Synthetic decision recalled in a fresh session | Correct source-linked recall; secret markers excluded, data deletion proven, no unintended upload |
| Router | Synthetic prompt with one explicitly approved local endpoint | No unapproved fallback, correct endpoint and tool semantics, no hidden provider cost |
| GUI | Resume one disposable session; check failure recovery | Same working directory/state, bounded permission, no public listener, no live data |
| ccusage / ccstatusline | Known synthetic or reviewed log fixture | Reasonable usage calculation; estimates labeled; no telemetry or leaked credentials in local-only trial |

## 導入優先度の考え方

- まず本体・公式ドキュメント・必要なスキルだけ。利用量計測も、ログの扱いを確認してから。
- 次に仕様駆動または開発手法を1つ選ぶ。品質ゲートに必要なテストフック、コード参照、ブラウザ検証は用途別に1件ずつ評価する。
- 並列エージェント管理、永続記憶、ルーティング、遠隔GUIは最後。前の段階の比較結果がないまま常駐サービスを追加しない。
- 複数の機能が重なるという表示は、このカタログの設計上の注意であり、動作互換性がないと実証したわけではない。

## Rollback

Before trial, record non-secret settings and a clean project snapshot. List touched files, hooks, MCP servers, processes, ports and account scopes. On rollback, follow reviewed upstream uninstall steps; disable only trial-specific hooks and services, remove only trial-owned data, revoke only trial credentials, and retest baseline. Never overwrite an existing personal profile or shared repository configuration.
