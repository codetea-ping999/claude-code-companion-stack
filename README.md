# Claude Code Companion Stack

**25 upstream projects, organized for adoption rather than mass installation.**

[日本語](README.ja.md) · [Full catalog](docs/CATALOG.en.md) · [Adoption experiments](docs/ADOPTION.md) · [Security and licensing](docs/SECURITY.md)

This independent reference kit collects five Anthropic-maintained resources and twenty external projects. Every entry links to the exact reviewed upstream README, includes its declared repository license and a practical risk note. The lightweight planner makes it easier to choose a small, purposeful toolchain and identify overlapping capabilities before adding complexity.

**Status:** Metadata and README review only. No combined runtime, automated installer, security audit, or claim of upstream compatibility. The 25 upstream projects are not included in this repository.

```mermaid
flowchart LR
    A[Official runtime] --> B[Choose one process]
    B --> C[Use only needed skills and MCP]
    C --> D[Tests and usage measurement]
    D --> E{Measured improvement?}
    E -->|Yes| F[Consider one advanced component]
    E -->|No| G[Keep baseline]
    F --> H[Human review and rollout]
```

## Choose what you need

| Area | Count | Components |
| --- | ---: | --- |
| Anthropic official | 5 | Claude Code, Skills, Plugins, Action, Cookbooks |
| Workflow | 3 | Superpowers, SuperClaude, Spec Kit |
| Component discovery | 4 | Templates, Awesome Claude Code, Agents, Subagents |
| Orchestration and memory | 3 | Ruflo, Claude Squad, Claude-Mem |
| MCP | 4 | Playwright MCP, Context7, Serena, MCP Servers |
| Quality and usage | 2 | TDD Guard, ccusage |
| Routing and UI | 4 | Router, opcode, claudecodeui, ccstatusline |

## Offline planner

Python 3.11+; standard library only. These commands read the checked-in catalog, not your Claude Code logs or configuration. No network requests or installations are made.

```sh
python3 toolkit.py validate
python3 toolkit.py list --category mcp
python3 toolkit.py show claude-mem
python3 toolkit.py profiles
python3 toolkit.py plan --profile spec-driven
python3 toolkit.py plan --profile spec-driven --add superpowers --json
python3 -m unittest discover -s tests -v
python3 render_catalog.py --check
```

The profiles (`starter`, `spec-driven`, `parallel`, `mcp-review`, `gui`, `memory`) are review sequences, not installation recipes. `--add` highlights overlap and licensing questions; warnings are not proof of runtime incompatibility. No tool is executed, even if selected. Start with one task and compare against the existing baseline. Keep a candidate only if it reduces effort or improves reliable completion. Advanced memory/routing/remote access requires separate data and permission review.

## Evidence and scope

- [25 pinned sources and bilingual notes](catalog.lock.json)
- [English catalog](docs/CATALOG.en.md) / [Japanese catalog](docs/CATALOG.ja.md)
- [Adoption experiments and metrics](docs/ADOPTION.md)
- [Security, licenses and updates](docs/SECURITY.md)
- [Separate memory-method review: Brainmaxxing (not included in the 25-item snapshot)](docs/MEMORY_REVIEW.md)
- [Software Factory: 10 workflow/runtime candidates (including one catalog overlap)](docs/SOFTWARE_FACTORY.md)

MIT applies only to original files in this index. Each upstream keeps its own terms and licenses. No Anthropic affiliation or endorsement is implied.
