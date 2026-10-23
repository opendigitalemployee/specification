import copy, json
from pathlib import Path
import unittest
from glossary import compose

ROOT=Path(__file__).resolve().parents[2]
class GlossaryTests(unittest.TestCase):
    def setUp(self):
        self.raw=(ROOT/'spec/glossary.json').read_bytes();self.base=json.loads(self.raw)
        self.ext=json.loads((ROOT/'examples/glossary-extension/glossary.json').read_text())
    def compose(self):return compose(self.base,self.ext,base_bytes=self.raw)
    def test_standalone_and_extension(self):
        self.assertEqual(compose(self.base),self.base)
        g=self.compose();self.assertEqual(len(g['terms']),len(self.base['terms'])+1)
        self.assertEqual(g['terms'][-1]['id'],'demo-file-post')
        self.assertEqual(g['terms'][-1]['seeAlso'],['communication-channel'])
        self.assertEqual(g['terms'][:-1],self.base['terms'])
    def test_wrong_base_bytes(self):
        with self.assertRaisesRegex(ValueError,'digest'):compose(self.base,self.ext,base_bytes=self.raw+b' ')
    def test_wrong_base_edition(self):
        self.ext['extends']['version']='old'
        with self.assertRaisesRegex(ValueError,'edition'):self.compose()
    def test_unknown_local_reference(self):
        self.ext['terms'][0]['seeAlso']=['missing']
        with self.assertRaisesRegex(ValueError,'Unknown local'):self.compose()
    def test_unknown_qualified_reference(self):
        self.ext['terms'][0]['seeAlso']=['ode:missing']
        with self.assertRaisesRegex(ValueError,'qualified'):self.compose()
    def test_duplicate_term(self):
        self.ext['terms'].append(copy.deepcopy(self.ext['terms'][0]))
        with self.assertRaisesRegex(ValueError,'Duplicate'):self.compose()
    def test_base_namespace_override(self):
        self.ext['namespace']='ode'
        with self.assertRaisesRegex(ValueError,'override'):self.compose()
    def test_chained_or_cyclic_base(self):
        self.base['extends']=copy.deepcopy(self.ext['extends'])
        with self.assertRaisesRegex(ValueError,'chained/cyclic'):self.compose()
    def test_composed_id_collision(self):
        t=copy.deepcopy(self.base['terms'][0]);t['id']='demo-file-post';self.base['terms'].append(t)
        with self.assertRaisesRegex(ValueError,'collision'):self.compose()
    def test_unknown_model_kind(self):
        self.ext['terms'][0]['modelKinds']=['Imagined']
        kinds={k for t in self.base['terms'] for k in t['modelKinds']}
        with self.assertRaisesRegex(ValueError,'model kind'):compose(self.base,self.ext,base_bytes=self.raw,known_kinds=kinds)
    def test_approved_translation_cannot_be_stale(self):
        t=self.ext['terms'][0];t['revision']=2;t['locales']['en']['status']='approved'
        with self.assertRaisesRegex(ValueError,'stale'):self.compose()

if __name__=='__main__':unittest.main()
