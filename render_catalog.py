#!/usr/bin/env python3
"""Render bilingual catalog tables from reviewed metadata, without network access."""
from __future__ import annotations
import argparse
from toolkit import ROOT, load_catalog, readme_url

LABELS = {
    'foundation': ('Official Anthropic resources', 'Anthropic公式'),
    'workflow': ('Development workflow', '開発手法'),
    'components': ('Component discovery', '部品・情報収集'),
    'orchestration': ('Orchestration and memory', '並列管理・記憶'),
    'mcp': ('MCP tools', 'MCPツール'),
    'quality': ('Quality and usage', '品質・利用量'),
    'routing-ui': ('Routing and interfaces', 'ルーティング・GUI')}


def md_cell(text):
    return text.replace('|', r'\|').replace('\n', ' ')


def render(data, lang):
    ja = lang == 'ja'
    lines = ['# Claude Code 25選：導入判断カタログ' if ja else '# Claude Code 25: adoption catalog', '',
             ('確認時刻（UTC）: ' if ja else 'Reviewed at (UTC): ') + data['verified_at_utc'], '',
             '上流メタデータ・固定SHAのREADMEを確認。インストール、実動、互換性、セキュリティ監査は未検証。ライセンスはGitHub検出値で、個別条件は上流を確認。' if ja else 'Repository metadata and pinned READMEs reviewed. Installation, runtime, interoperability and security audits are unverified. License column is GitHub metadata; inspect each upstream component.', '']
    for category, names in LABELS.items():
        lines += [f'## {names[1] if ja else names[0]}', '', '| 上流（固定README） | 用途 | ライセンス | 導入時の確認 |' if ja else '| Upstream (pinned README) | Purpose | License | Review before use |', '| --- | --- | --- | --- |']
        for row in data['items']:
            if row['category'] != category: continue
            lines.append('| ' + ' | '.join([f'[{row["repository"]}]({readme_url(row)})', md_cell(row['summary_'+lang]), md_cell(row['license']), md_cell(row['caution_'+lang])])+' |')
        lines.append('')
    return '\n'.join(lines).rstrip()+'\n'


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--check', action='store_true'); args=p.parse_args(); data=load_catalog()
    for lang in ('en','ja'):
        path=ROOT/'docs'/f'CATALOG.{lang}.md'; expected=render(data,lang)
        if args.check:
            if not path.exists() or path.read_text(encoding='utf-8') != expected:
                print(f'Catalog drift: {path.name}'); return 1
        else: path.write_text(expected,encoding='utf-8')
    print('Catalog tables current'); return 0

if __name__=='__main__': raise SystemExit(main())
