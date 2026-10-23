"""Structural boundaries for identities, spaces, stakeholders and performers."""
import copy
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from jsonschema import ValidationError
import package_contract as contract

ROOT=Path(__file__).resolve().parents[2]


class ContextTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'package'
        shutil.copytree(ROOT/'examples/context-personal',self.path)

    def read(self,name):
        return contract.read(self.path/('objects/'+name+'.json'))

    def change(self,name,fn):
        path=self.path/('objects/'+name+'.json');obj=contract.read(path)
        fn(obj['spec']);path.write_text(json.dumps(obj)+'\n')

    def verify(self):
        lock=contract.read(self.path/'package.lock.json')
        lock['files']={name:hashlib.sha256((self.path/name).read_bytes()).hexdigest() for name in lock['files']}
        (self.path/'package.lock.json').write_text(json.dumps(lock))
        return contract.check(self.path,ROOT)

    def rejects(self,name,fn):
        self.change(name,fn)
        with self.assertRaises((ValueError,ValidationError)):self.verify()

    def test_three_complete_examples(self):
        for name in ['personal','family','company']:
            result=contract.check(ROOT/'examples'/('context-'+name),ROOT)
            self.assertEqual(result['externalDependencies'],0)
            self.assertFalse(result['authorityVerified'])

    def test_outsider_is_stakeholder_without_membership(self):
        s=self.read('space-marina')['spec']
        outsider=s['stakeholders'][1]['partyRef']
        self.assertNotIn(outsider,[m['memberRef'] for m in s['memberships']])
        self.verify()

    def repin_inventory(self, manifest):
        (self.path/'manifest.json').write_text(json.dumps(manifest))
        lock=contract.read(self.path/'package.lock.json')
        paths=['manifest.json']+[i['path'] for i in manifest['objects']+manifest['resources']]
        lock['files']={p:hashlib.sha256((self.path/p).read_bytes()).hexdigest() for p in paths}
        (self.path/'package.lock.json').write_text(json.dumps(lock))

    def test_minimal_home_needs_no_environment_or_organization(self):
        self.change('space-marina',lambda s:(s.pop('environmentRefs'),s.pop('roleRefs'),s.pop('assignmentRefs'),s.pop('directory'),s.update(stakeholders=[],memberships=s['memberships'][:2])))
        manifest=contract.read(self.path/'manifest.json')
        manifest['packageType']='environment'
        manifest['entrypoints']={'spaces':manifest['entrypoints']['spaces']}
        keep={'objects/marina.json','objects/agent-personal.json','objects/space-marina.json'}
        for item in manifest['objects']:
            if item['path'] not in keep:(self.path/item['path']).unlink()
        manifest['objects']=[i for i in manifest['objects'] if i['path'] in keep]
        self.repin_inventory(manifest)
        self.assertEqual(self.verify()['objects'],3)

    def test_working_space_can_differ_from_home(self):
        home=self.read('agent-personal')['spec']['homeSpaceRef']
        space=self.read('space-marina');space['id']+='-work'
        for name in ('roleRefs','assignmentRefs','directory'):space['spec'].pop(name)
        ref={'objectId':space['id'],'version':space['version']}
        (self.path/'objects/working-space.json').write_text(json.dumps(space))
        self.change('assistant-personal',lambda s:s.update(spaceRef=ref))
        manifest=contract.read(self.path/'manifest.json')
        manifest['objects'].append(dict(id=space['id'],version=space['version'],kind='Space',path='objects/working-space.json'))
        self.repin_inventory(manifest);self.verify()
        self.assertEqual(self.read('agent-personal')['spec']['homeSpaceRef'],home)
        self.rejects('working-space',lambda s:s['memberships'][1].update(status='retired'))

    def test_home_requires_active_membership(self):
        self.rejects('space-marina',lambda s:s['memberships'][-1].update(status='retired'))

    def test_home_must_be_space(self):
        self.rejects('agent-personal',lambda s:s.update(homeSpaceRef={'objectId':'urn:ode:example:context-personal:environment','version':'1.0.0'}))

    def test_identity_and_working_space_are_paired(self):
        self.rejects('assistant-personal',lambda s:s.pop('spaceRef'))

    def test_duplicate_member(self):
        self.rejects('space-marina',lambda s:s['memberships'].append(copy.deepcopy(s['memberships'][0])))

    def test_duplicate_stakeholder(self):
        self.rejects('space-marina',lambda s:s['stakeholders'].append(copy.deepcopy(s['stakeholders'][0])))

    def test_unknown_and_known_party_are_exclusive(self):
        self.rejects('space-marina',lambda s:s['stakeholders'][0].update(unresolvedParty={'description':'unknown','identityStatus':'unknown','existenceStatus':'unconfirmed'}))

    def test_party_cannot_be_environment(self):
        self.rejects('space-marina',lambda s:s['stakeholders'][0].update(partyRef={'objectId':'urn:ode:example:context-personal:environment','version':'1.0.0'}))

    def test_concern_needs_source(self):
        self.rejects('space-marina',lambda s:s['stakeholders'][0]['concerns'][0]['basis'].pop('source'))

    def test_concern_needs_claim_status(self):
        self.rejects('space-marina',lambda s:s['stakeholders'][0]['concerns'][0]['basis'].pop('kind'))

    def test_invalid_date(self):
        self.rejects('space-marina',lambda s:s['stakeholders'][0]['concerns'][0]['basis'].update(recordedAt='yesterday'))

    def test_missing_conflict_target(self):
        self.rejects('space-marina',lambda s:s['stakeholders'][0]['concerns'][0].update(conflictsWith=['missing']))

    def test_resolved_concern_needs_decision(self):
        self.rejects('space-marina',lambda s:s['stakeholders'][0]['concerns'][0]['handling'].update(status='resolved'))

    def test_representation_needs_separate_mandate(self):
        self.rejects('space-marina',lambda s:s['stakeholders'][0].update(representation={'representativeRef':s['responsiblePartyRef'],'status':'recorded','scope':'scheduling'}))

    def test_reviewed_map_needs_reviewer_and_time(self):
        self.rejects('space-marina',lambda s:s['stakeholderReview'].update(status='reviewed'))

    def test_human_must_be_individual(self):
        self.rejects('marina',lambda s:s.update(category='family'))

    def test_contextual_work_needs_performer(self):
        self.rejects('work',lambda s:s['steps'][1]['contributions'][0].pop('performerRef'))

    def test_actor_kind_must_match_performer(self):
        self.rejects('work',lambda s:s['steps'][0]['contributions'][0].update(actor='human'))

    def test_interaction_is_typed(self):
        self.rejects('interaction',lambda s:s['participants'][0].update(role='owner'))

    def test_old_drafts_rejected(self):
        for version in ['0.1.0-draft','0.2.0-draft']:
            with self.assertRaisesRegex(ValueError,'Unsupported specification'):
                contract.schema_directory(ROOT,version)


if __name__=='__main__':unittest.main()
