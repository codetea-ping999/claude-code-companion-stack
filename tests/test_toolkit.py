import copy
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import toolkit
import render_catalog

class CatalogTests(unittest.TestCase):
    def setUp(self): self.data = toolkit.load_catalog()
    def test_all_25(self):
        self.assertEqual(len(self.data['items']),25)
        self.assertEqual(len(toolkit.select(self.data, origin='anthropic')),5)
        self.assertEqual(len(toolkit.select(self.data, origin='external')),20)
    def test_categories(self):
        expected={'foundation':5,'workflow':3,'components':4,'orchestration':3,'mcp':4,'quality':2,'routing-ui':4}
        self.assertEqual({k:len(toolkit.select(self.data,k)) for k in expected},expected)
    def test_known_external_name(self):
        self.assertIn('SuperClaude-Org/SuperClaude_Framework',[x['repository'] for x in self.data['items']])
    def test_bad_count(self):
        self.data['items'].pop()
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_duplicate_id(self):
        self.data['items'][1]['id']=self.data['items'][0]['id']
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_duplicate_repository_casefold(self):
        self.data['items'][1]['repository']=self.data['items'][0]['repository'].upper()
        self.data['items'][1]['url']='https://github.com/'+self.data['items'][1]['repository']
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_bad_sha(self):
        self.data['items'][0]['commit']='main'
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_bad_url(self):
        self.data['items'][0]['url']='https://example.com/anthropics/claude-code'
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_bad_readme_path(self):
        for path in ('../../README.md','/etc/passwd','a/../README.md','README.md?x'):
            d=copy.deepcopy(self.data); d['items'][0]['readme_path']=path
            with self.subTest(path=path), self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(d)
    def test_bad_origin(self):
        self.data['items'][0]['origin']='external'
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_bad_role(self):
        self.data['items'][0]['role']='execute'
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_bad_stage(self):
        self.data['items'][0]['stage']=True
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_bad_verification(self):
        self.data['items'][0]['verification']='runtime-tested'
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_bad_profile(self):
        self.data['profiles']['starter']['items'].append('missing')
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_no_duplicate_profile_entries(self):
        self.data['profiles']['starter']['items'].append('claude-code')
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.validate(self.data)
    def test_readme_link_exact(self):
        r=self.data['items'][0]
        self.assertEqual(toolkit.readme_url(r),f'{r["url"]}/blob/{r["commit"]}/{r["readme_path"]}')
    def test_rendered_documents(self):
        for lang in ('en','ja'):
            doc=render_catalog.render(self.data,lang)
            self.assertEqual(doc,(toolkit.ROOT/'docs'/f'CATALOG.{lang}.md').read_text(encoding='utf-8'))
            for r in self.data['items']: self.assertIn(toolkit.readme_url(r),doc)
    def test_invalid_json(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'bad.json'; path.write_text('{')
            with self.assertRaises(ValueError): toolkit.load_catalog(path)

class PlannerTests(unittest.TestCase):
    def setUp(self): self.data=toolkit.load_catalog()
    def test_plan_order_and_mode(self):
        for profile in self.data['profiles']:
            p=toolkit.make_plan(self.data,profile)
            self.assertEqual(p['mode'],'review-only-no-execution')
            steps=[r['stage'] for r in p['components']]
            self.assertEqual(steps,sorted(steps))
    def test_overlap_workflow(self):
        p=toolkit.make_plan(self.data,'spec-driven',['superpowers'])
        self.assertTrue(any(w['type']=='overlap-review' and set(w['components'])=={'spec-kit','superpowers'} for w in p['warnings']))
    def test_overlap_session_manager(self):
        p=toolkit.make_plan(self.data,'parallel',['ruflo'])
        self.assertTrue(any(w['type']=='overlap-review' and set(w['components'])=={'claude-squad','ruflo'} for w in p['warnings']))
    def test_overlap_gui(self):
        p=toolkit.make_plan(self.data,'gui',['claudecodeui'])
        self.assertTrue(any(w['type']=='overlap-review' and set(w['components'])=={'opcode','claudecodeui'} for w in p['warnings']))
    def test_license_review(self):
        p=toolkit.make_plan(self.data,'parallel')
        self.assertTrue(any(w['type']=='license-review' and w['components']==['claude-squad'] for w in p['warnings']))
    def test_archived_review(self):
        self.data['items'][0]['archived']=True
        p=toolkit.make_plan(self.data,'starter'); self.assertTrue(any(w['type']=='archived' for w in p['warnings']))
    def test_dedup_additions(self):
        p=toolkit.make_plan(self.data,'starter',['ccusage','ccusage'])
        self.assertEqual(len(p['components']),3)
    def test_unknown_profile(self):
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.make_plan(self.data,'bad')
    def test_unknown_component(self):
        with self.assertRaises(toolkit.InvalidCatalog): toolkit.make_plan(self.data,'starter',['unknown'])
    def test_input_not_modified(self):
        before=copy.deepcopy(self.data); toolkit.make_plan(self.data,'starter',['spec-kit']); self.assertEqual(before,self.data)

class CLITests(unittest.TestCase):
    def run_cli(self,args):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
            # Check our tool cannot reach network or launch subprocesses during normal calls.
            with patch('socket.socket',side_effect=AssertionError('network not allowed')), patch('subprocess.Popen',side_effect=AssertionError('process not allowed')):
                code=toolkit.main(args)
        return code,out.getvalue(),err.getvalue()
    def test_validate(self):
        code,out,_=self.run_cli(['validate']); self.assertEqual(code,0); self.assertIn('25 records',out)
    def test_list_filter(self):
        code,out,_=self.run_cli(['list','--category','mcp','--json']); self.assertEqual(code,0); self.assertEqual(len(json.loads(out)),4)
    def test_show(self):
        code,out,_=self.run_cli(['show','claude-mem','--json']); self.assertEqual(code,0); self.assertEqual(json.loads(out)['id'],'claude-mem')
    def test_unknown_show(self):
        code,_,err=self.run_cli(['show','not-a-tool']); self.assertEqual(code,2); self.assertIn('unknown',err)
    def test_plan_json(self):
        code,out,_=self.run_cli(['plan','--profile','gui','--add','claudecodeui','--json']); self.assertEqual(code,0); self.assertEqual(json.loads(out)['mode'],'review-only-no-execution')
    def test_invalid_plan(self):
        code,_,err=self.run_cli(['plan','--profile','starter','--add','unknown']); self.assertEqual(code,2); self.assertIn('unknown',err)
    def test_profiles(self):
        code,out,_=self.run_cli(['profiles']); self.assertEqual(code,0); self.assertIn('spec-driven',out)

if __name__=='__main__': unittest.main()
