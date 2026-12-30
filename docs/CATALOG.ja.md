# Claude Code 25選：導入判断カタログ

確認時刻（UTC）: 2026-12-30T15:09:23+00:00

上流メタデータ・固定SHAのREADMEを確認。インストール、実動、互換性、セキュリティ監査は未検証。ライセンスはGitHub検出値で、個別条件は上流を確認。

## Anthropic公式

| 上流（固定README） | 用途 | ライセンス | 導入時の確認 |
| --- | --- | --- | --- |
| [anthropics/claude-code](https://github.com/anthropics/claude-code/blob/705f5bd48dadf27760f57b10db3c4b70f8691dc7/README.md) | Claude Code本体・公式ドキュメント | UNDETERMINED | 公式配布経路と契約条件を確認。リポジトリ本体を再配布しない。 |
| [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/README.md) | 公式の用途別スキル見本 | UNDETERMINED | 個別スキルのスクリプト・権限・ライセンスを確認。必要分のみ。 |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/README.md) | Anthropic管理のプラグイン一覧 | Apache-2.0 | 第三者製も含む。個別のフック・権限・ライセンスを確認。 |
| [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action/blob/b4703608000d30d6a111cd21abd87d051ab75da9/README.md) | GitHub上の課題・PR対応 | MIT | Actionsの最小権限、外部PR入力、シークレット、利用料金を個別確認。 |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/README.md) | Claude APIの実装パターン・例題 | MIT | 実行例は本番機能ではない。ノートブックの外部送信・課金に注意。 |

## 開発手法

| 上流（固定README） | 用途 | ライセンス | 導入時の確認 |
| --- | --- | --- | --- |
| [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md) | 設計・TDD・レビューなど開発手法をスキル化 | MIT | 開発手法は一つから。セッションフックとテレメトリー設定を確認。 |
| [SuperClaude-Org/SuperClaude_Framework](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/README.md) | コマンド・ペルソナによる開発支援 | MIT | 設定の変更と任意MCPを確認。重複する手法を一括導入しない。 |
| [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/README.md) | 仕様駆動開発の手順化 | MIT | 隔離プロジェクトで試し、生成される仕様・設定の差分を確認。 |

## 部品・情報収集

| 上流（固定README） | 用途 | ライセンス | 導入時の確認 |
| --- | --- | --- | --- |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/blob/eddb3e287e83e2bf26e9675e9cc7d918b1475003/README.md) | エージェント・フック・MCP等の部品集 | MIT | 個別部品と設定差分を確認。まとめてインストールしない。 |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code/blob/e1d3c67a7181cda5b05a2d7920ddadb315cf8893/README.md) | Claude Code周辺ツール探索用リンク集 | NOASSERTION | 一覧の掲載は安全性・品質の保証ではない。リンク先を個別確認。 |
| [wshobson/agents](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/README.md) | 複数のAI開発ツール向けエージェント・スキル集 | MIT | 対象ツール向け変換・権限・フックを個別確認。 |
| [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents/blob/bb1ae62123a2025aa66124393cca74157f5e15ac/README.md) | 役割別サブエージェントテンプレート | MIT | 必要最小限の役割だけ選び、ツール権限・役割重複を確認。 |

## 並列管理・記憶

| 上流（固定README） | 用途 | ライセンス | 導入時の確認 |
| --- | --- | --- | --- |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo/blob/8e86f2d094c9b6ddf351f2408cbdf1dd3140388a/README.md) | 複数エージェントの調整・記憶・実行管理 | MIT | 初期化でフック・記憶・MCP等が入る。別環境で稼働上限を設定。 |
| [smtg-ai/claude-squad](https://github.com/smtg-ai/claude-squad/blob/070eb9387cda2be2e64aa1a32ee81be160c457a1/README.md) | Git worktreeで分離した並列セッション管理 | AGPL-3.0 | ブランチとworktreeを分離。push・セッション数・費用を制御。AGPL確認。 |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/blob/0bfbe08e962acc1c4cd1fd671dc5eb6526ab15e7/README.md) | セッション間の作業記憶と呼び出し | Apache-2.0 | 作業・スクリーンショットを保存。READMEでは分析と自動更新が既定ON、クラウド同期は任意。隔離検証では分析・自動更新を切り、クラウド通信なしを確認。 |

## MCPツール

| 上流（固定README） | 用途 | ライセンス | 導入時の確認 |
| --- | --- | --- | --- |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp/blob/75f4181ec2bb2517c8483f28540f4d7805a589e8/README.md) | MCP経由のブラウザ操作とUI検証 | Apache-2.0 | 専用ブラウザプロファイルとlocalhost。個人ログインや無制限操作を避ける。 |
| [upstash/context7](https://github.com/upstash/context7/blob/98a38b71cfd5867f424f9f485d66212d86d90155/README.md) | ライブラリのバージョン別ドキュメント取得 | MIT | 外部照会・APIキー利用を確認。非公開コードや秘密情報を送らない。 |
| [oraios/serena](https://github.com/oraios/serena/blob/8fbaa08f2eb668316f7e9261fb595fe8f255561e/README.md) | 意味解析によるコード検索・編集 | NOASSERTION | 対象プロジェクトと編集権限を限定。本体GPL-3.0-or-later、SolidLSPはMIT。 |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers/blob/aeb33c4a7f9761f1428760579209344cbb7cb997/README.md) | MCPの参照サーバー実装集 | NOASSERTION | サーバー単位で権限と保守状態を確認。参考実装を本番安全とみなさない。 |

## 品質・利用量

| 上流（固定README） | 用途 | ライセンス | 導入時の確認 |
| --- | --- | --- | --- |
| [nizos/tdd-guard](https://github.com/nizos/tdd-guard/blob/3e65d779f7fa2f12cc6ac1e7eaaea79ffcf820d9/README.md) | フックでテスト先行を支援 | MIT | ユーザー権限でフック実行。隔離リポジトリで阻止・例外条件を確認。 |
| [ccusage/ccusage](https://github.com/ccusage/ccusage/blob/8947d3d331cd83876a48946a0431df11ceea434e/README.md) | 利用量・推定コストをログから集計 | MIT | ログは機密。公式のテレメトリー仕様を確認し、オフラインまたはDO_NOT_TRACK=1を検証。 |

## ルーティング・GUI

| 上流（固定README） | 用途 | ライセンス | 導入時の確認 |
| --- | --- | --- | --- |
| [musistudio/claude-code-router](https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/README.md) | 複数モデル・提供元のルーティング | MIT | 資格情報・接続先・料金・ツール互換・契約を確認。ローカル待受に限定。 |
| [winfunc/opcode](https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/README.md) | Claude Code用デスクトップGUI | AGPL-3.0 | セッション・ファイル権限とAGPL条件を確認。 |
| [siteboon/claudecodeui](https://github.com/siteboon/claudecodeui/blob/08081772eb681eaa4e590761bad01bc5efcb27de/README.md) | Web・モバイルからの開発セッション管理 | AGPL-3.0 | 遠隔操作は要注意。隔離・ローカル待受・認証を先に確認。AGPL確認。 |
| [sirmalloc/ccstatusline](https://github.com/sirmalloc/ccstatusline/blob/0c94df755665ed7794f082863821fd5f428cdf60/README.md) | ターミナルのステータス表示カスタマイズ | MIT | ステータスコマンド・フック・設定差分を確認。プロンプト・キーを表示しない。 |
