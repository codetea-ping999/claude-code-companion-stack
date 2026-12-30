# Claude Code 25: adoption catalog

Reviewed at (UTC): 2026-12-30T15:09:23+00:00

Repository metadata and pinned READMEs reviewed. Installation, runtime, interoperability and security audits are unverified. License column is GitHub metadata; inspect each upstream component.

## Official Anthropic resources

| Upstream (pinned README) | Purpose | License | Review before use |
| --- | --- | --- | --- |
| [anthropics/claude-code](https://github.com/anthropics/claude-code/blob/705f5bd48dadf27760f57b10db3c4b70f8691dc7/README.md) | Claude Code runtime and official reference | UNDETERMINED | Official distribution; account and provider terms apply; not an open-source code license. |
| [anthropics/skills](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/README.md) | Official illustrative agent skills | UNDETERMINED | Review individual skill scripts and licenses; install only useful skills. |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/README.md) | Anthropic-managed plugin directory | Apache-2.0 | Third-party entries retain their own maintainers and licenses; review hooks. |
| [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action/blob/b4703608000d30d6a111cd21abd87d051ab75da9/README.md) | Claude-assisted GitHub issue and pull request workflows | MIT | Workflow permissions, untrusted PR content, secrets and API usage need controls. |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/README.md) | API examples and implementation patterns | MIT | Not a production package; notebooks may perform external calls or incur charges. |

## Development workflow

| Upstream (pinned README) | Purpose | License | Review before use |
| --- | --- | --- | --- |
| [obra/superpowers](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md) | Engineering practices packaged as agent skills | MIT | One process layer first; review automatic session hooks and telemetry settings. |
| [SuperClaude-Org/SuperClaude_Framework](https://github.com/SuperClaude-Org/SuperClaude_Framework/blob/7fa81ae2d3f2166dd3235882de6fb92f15297c65/README.md) | Commands and structured development configuration | MIT | Check settings changes and optional MCP servers; avoid redundant process layers. |
| [github/spec-kit](https://github.com/github/spec-kit/blob/571736d35db0f0611f2faf90bc0703f2eb632670/README.md) | Specification-led engineering workflows | MIT | Use on a disposable project first; check generated files and chosen process. |

## Component discovery

| Upstream (pinned README) | Purpose | License | Review before use |
| --- | --- | --- | --- |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/blob/eddb3e287e83e2bf26e9675e9cc7d918b1475003/README.md) | Community component registry and installer | MIT | Inspect each component and installation diff; avoid whole-stack installs. |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code/blob/e1d3c67a7181cda5b05a2d7920ddadb315cf8893/README.md) | Curated discovery index, not an executable stack | NOASSERTION | Catalog links are not endorsements; check each upstream and license. |
| [wshobson/agents](https://github.com/wshobson/agents/blob/6bd882757248cbe78282d8625b61fec169bf3045/README.md) | Multi-harness skills and plugin collection | MIT | Review the selected adapter, tool access and generated hook configuration. |
| [VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents/blob/bb1ae62123a2025aa66124393cca74157f5e15ac/README.md) | Specialist subagent templates | MIT | Choose a small role set; verify allowed tools and overlap. |

## Orchestration and memory

| Upstream (pinned README) | Purpose | License | Review before use |
| --- | --- | --- | --- |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo/blob/8e86f2d094c9b6ddf351f2408cbdf1dd3140388a/README.md) | Agent orchestration, memory and coordination harness | MIT | Initialization can add agents, hooks, memory and MCP; isolate and bound concurrency. |
| [smtg-ai/claude-squad](https://github.com/smtg-ai/claude-squad/blob/070eb9387cda2be2e64aa1a32ee81be160c457a1/README.md) | Parallel terminal agent sessions with Git worktrees | AGPL-3.0 | Separate worktrees and branches; control push, session count and costs. AGPL review. |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem/blob/0bfbe08e962acc1c4cd1fd671dc5eb6526ab15e7/README.md) | Cross-session context capture and recall | Apache-2.0 | Captures activity/screenshots; README says analytics and auto-update are enabled by default, cloud sync opt-in. Disable analytics/auto-update and verify no cloud traffic in an isolated evaluation. |

## MCP tools

| Upstream (pinned README) | Purpose | License | Review before use |
| --- | --- | --- | --- |
| [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp/blob/75f4181ec2bb2517c8483f28540f4d7805a589e8/README.md) | Browser automation via MCP | Apache-2.0 | Use a separate browser profile and loopback; no personal login or arbitrary navigation by default. |
| [upstash/context7](https://github.com/upstash/context7/blob/98a38b71cfd5867f424f9f485d66212d86d90155/README.md) | Version-aware library documentation retrieval | MIT | Network queries and API key may be required; do not include private source or secrets. |
| [oraios/serena](https://github.com/oraios/serena/blob/8fbaa08f2eb668316f7e9261fb595fe8f255561e/README.md) | Semantic code navigation and editing | NOASSERTION | Restrict project roots and write tools; Serena app GPL-3.0-or-later, SolidLSP MIT. |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers/blob/aeb33c4a7f9761f1428760579209344cbb7cb997/README.md) | MCP reference server implementations | NOASSERTION | Review each server and archived status; examples are not automatically production-safe. |

## Quality and usage

| Upstream (pinned README) | Purpose | License | Review before use |
| --- | --- | --- | --- |
| [nizos/tdd-guard](https://github.com/nizos/tdd-guard/blob/3e65d779f7fa2f12cc6ac1e7eaaea79ffcf820d9/README.md) | Hook-based test-first policy enforcement | MIT | Hooks execute with user permissions; validate blocking and exemptions on a toy repository. |
| [ccusage/ccusage](https://github.com/ccusage/ccusage/blob/8947d3d331cd83876a48946a0431df11ceea434e/README.md) | Usage and estimated cost reports from agent logs | MIT | Logs are sensitive. Official releases describe telemetry; use offline mode or DO_NOT_TRACK=1 and verify. |

## Routing and interfaces

| Upstream (pinned README) | Purpose | License | Review before use |
| --- | --- | --- | --- |
| [musistudio/claude-code-router](https://github.com/musistudio/claude-code-router/blob/6b6ca0cbc47398fb95d55cf01cc5734d45da1130/README.md) | Model/provider routing and control plane | MIT | Credentials, endpoint trust, cost, tool compatibility and provider terms require review; pin loopback. |
| [winfunc/opcode](https://github.com/winfunc/opcode/blob/c24004d3bbc910bd30b49d402daec254dac26ab2/README.md) | Desktop interface for Claude Code sessions and agents | AGPL-3.0 | Session access, filesystem permissions and AGPL obligations require review. |
| [siteboon/claudecodeui](https://github.com/siteboon/claudecodeui/blob/08081772eb681eaa4e590761bad01bc5efcb27de/README.md) | Web/mobile interface for development agent sessions | AGPL-3.0 | Remote access is sensitive: isolated workspaces, local binding and authentication first. AGPL review. |
| [sirmalloc/ccstatusline](https://github.com/sirmalloc/ccstatusline/blob/0c94df755665ed7794f082863821fd5f428cdf60/README.md) | Custom terminal status information | MIT | Review statusline commands, hooks and settings diff; avoid exposing prompts or keys. |
