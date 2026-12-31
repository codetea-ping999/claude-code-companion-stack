# Claude Code Companion Stack

**Claude Code関連25リポジトリを、全部入れるのではなく、選んで使うための集約キット。**

[English](README.md) · [25件の詳細一覧](docs/CATALOG.ja.md) · [導入実験](docs/ADOPTION.md) · [セキュリティ・ライセンス](docs/SECURITY.md)

Anthropic管理の公式5件と、それ以外の外部20件を用途別に整理。確認した上流READMEのコミットを固定し、ライセンス、用途、リスクを記録しています。Pythonの軽量な計画CLIで、必要なツールを絞り、機能の重複を確認できます。

**検証範囲：上流メタデータとREADMEの確認。25件を実際にインストール・同時稼働させた統合製品ではありません。** 上流のコードやバイナリは同梱していません。

```mermaid
flowchart LR
    A[公式本体] --> B[開発手法を1つ選ぶ]
    B --> C[必要なスキル・MCPだけ]
    C --> D[テストと利用量の計測]
    D --> E{同じ課題で改善した?}
    E -->|改善| F[高度な機能を1つ追加検討]
    E -->|改善なし| G[現行維持]
    F --> H[人間のレビュー・導入判断]
```

| 分類 | 件数 | 内容 |
| --- | ---: | --- |
| 公式 | 5 | Claude Code、Skills、Plugins、Action、Cookbooks |
| 開発手法 | 3 | Superpowers、SuperClaude、Spec Kit |
| 部品・情報収集 | 4 | Templates、Awesome Claude Code、Agents、Subagents |
| 並列管理・記憶 | 3 | Ruflo、Claude Squad、Claude-Mem |
| MCP | 4 | Playwright MCP、Context7、Serena、MCP Servers |
| 品質・利用量 | 2 | TDD Guard、ccusage |
| ルーティング・GUI | 4 | Router、opcode、claudecodeui、ccstatusline |

## 使い方（読み取り専用）

Python 3.11以上、追加依存不要。ネットワーク通信、インストール、Claude Code設定や履歴の読み取りは行いません。

```sh
python3 toolkit.py validate
python3 toolkit.py list --category mcp
python3 toolkit.py show claude-mem
python3 toolkit.py profiles
python3 toolkit.py plan --profile spec-driven
python3 toolkit.py plan --profile spec-driven --add superpowers --json
python3 -m unittest discover -s tests -v
```

`starter`（最小構成）、`spec-driven`（仕様駆動）、`parallel`（並列管理）、`mcp-review`（MCP評価）、`gui`（GUI）、`memory`（記憶）の6案。いずれも**導入計画**で、コマンドを実行する機能ではありません。`--add`で追加候補の重複とライセンス上の確認事項を表示できます。動作上の競合を実証したという意味ではありません。

最初は既存環境と同じ課題を使い、完了率・手直し・時間・トークン・費用で効果を比べ、改善するものだけ採用する方針を推奨します。

- [25件の日本語詳細](docs/CATALOG.ja.md)
- [確認済み上流SHAと注意事項](catalog.lock.json)
- [最小実験の合格条件](docs/ADOPTION.md)
- [権限・データ・ライセンス](docs/SECURITY.md)
- [記憶・振り返りの追加候補：Brainmaxxing（25件の一覧とは別資料）](docs/MEMORY_REVIEW.md)
- [ソフトウェアファクトリー：工程・実行基盤10候補（既存1件重複）](docs/SOFTWARE_FACTORY.md)

MITライセンスはこのリポジトリの独自コード・文書に限ります。各上流の条件を尊重し、Anthropicとの提携・公式認定を示すものではありません。
