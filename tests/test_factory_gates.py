"""Structural checks of stored documentary evidence, not upstream runtime tests."""
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]

class FactoryGateNotes(unittest.TestCase):
    def setUp(self):
        self.d=json.loads((ROOT/'docs/software-factory.sources.json').read_text(encoding='utf8'))
        self.doc=(ROOT/'docs/SOFTWARE_FACTORY.md').read_text(encoding='utf8')
        self.rev=self.d['operational_gate_review']
    def test_catalog_count_unchanged(self):
        self.assertEqual(len(self.d['entries']),10)
        self.assertEqual(sum(bool(r.get('existing_catalog_reference')) for r in self.d['entries']),1)
    def test_existing_pstack_ref(self):
        r=next(r for r in self.d['entries'] if r['repo']=='cursor/plugins')
        ps=self.rev['pstack']; self.assertEqual(r['commit'],ps['commit']); self.assertFalse(ps['tree_truncated'])
        self.assertEqual(len(ps['skill_paths']),3); self.assertEqual(len(ps['playbook_paths']),22)
        self.assertEqual(len(set(ps['playbook_paths'])),22); self.assertEqual(ps['runtime_command_availability'],'unverified')
        for path in ps['skill_paths']: self.assertIn(path,r['reviewed_skill_paths']); self.assertIn(r['url']+'/blob/'+r['commit']+'/'+path,self.doc)
    def test_playwright_reference_not_catalog_item(self):
        s=self.rev['playwright_supporting_docs']; self.assertEqual(s['repo'],'microsoft/playwright'); self.assertNotIn(s['repo'],[x['repo'] for x in self.d['entries']])
        self.assertIn('docs/src/videos.md',s['reviewed_paths']); self.assertIn('docs/src/test-assertions-js.md',s['reviewed_paths'])
        for path in ('docs/src/videos.md','docs/src/test-assertions-js.md'): self.assertIn(s['url']+'/blob/'+s['commit']+'/'+path,self.doc)
    def test_operator_guards(self):
        self.assertEqual(set(self.rev['gates']),{'one-defect-one-pr','independent-verify-review-exact-head','browser-video-and-assertions','bounded-synthetic-adversarial-qa','human-login-payment-approval','human-merge-approval-no-auto-merge'})
        self.assertIn('not been independently reproduced',self.doc); self.assertIn('not automatic merges',self.doc)

if __name__=='__main__': unittest.main()
