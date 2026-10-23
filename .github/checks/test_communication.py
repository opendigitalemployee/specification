"""Declared routing and permission boundaries; no transport is contacted."""
import copy
import json
from pathlib import Path
import unittest
from communication import contact, route, validate, pin
from package_contract import check

ROOT=Path(__file__).resolve().parents[2]
BEFORE='2026-10-22T11:59:59Z'
AFTER='2026-10-22T12:00:00Z'

def graph(context='personal'):
    return {(o['id'],o['version']):o for p in (ROOT/'examples'/('context-'+context)/'objects').glob('*.json') for o in [json.loads(p.read_text())]}

class CommunicationTests(unittest.TestCase):
    def setUp(self):self.objects=graph()
    def obj(self,suffix):return next(o for o in self.objects.values() if o['id'].endswith(':'+suffix))
    def ref(self,suffix):return pin(self.obj(suffix))
    def route(self,when=AFTER):return route(self.objects,self.ref('coordinator-address'),self.ref('space-marina'),self.ref('record-channel'),when)
    def contact(self,**kw):
        args=dict(intent='information',as_of=AFTER)
        args.update(kw)
        return contact(self.objects,self.ref('coordinator-contact'),self.ref('personal-address'),self.ref('coordinator-address'),**args)
    def test_three_contexts_handover_preserves_role(self):
        for context in ('personal','family','company'):
            with self.subTest(context=context):
                objects=graph(context);check(ROOT/'examples'/('context-'+context),ROOT)
                role=next(o for o in objects.values() if o['kind']=='Identity' and o['spec']['identityKind']=='role')
                channel=next(o for o in objects.values() if o['id'].endswith(':record-channel'))
                space=role['spec']['target']['spaceRef']
                old=route(objects,pin(role),space,pin(channel),BEFORE);new=route(objects,pin(role),space,pin(channel),AFTER)
                self.assertEqual((old['status'],new['status']),('resolved','resolved'))
                self.assertEqual(old['identityRef'],new['identityRef'])
                self.assertNotEqual(old['holderRef'],new['holderRef'])
                self.assertNotEqual(old['assignmentRef'],new['assignmentRef'])
                self.assertFalse(new['permissionGranted']);self.assertFalse(new['runtimeVerified'])
    def test_role_routing_retains_forwarded_personal_identity(self):
        r=self.route();self.assertEqual(r['holderRef'],self.ref('successor'))
        self.assertEqual(r['viaPersonalIdentityRef'],self.ref('successor-address'))
    def test_multiple_holders_are_ambiguous(self):
        self.obj('previous-holder')['spec'].update(until=None,status='active')
        self.assertEqual(self.route()['status'],'ambiguous')
    def test_vacancy(self):
        self.obj('current-holder')['spec']['since']='2026-10-23T00:00:00Z'
        self.assertEqual(self.route()['status'],'unresolved')
    def test_disputed_holder(self):
        self.obj('current-holder')['spec']['status']='disputed'
        self.assertEqual(self.route()['status'],'unresolved')
    def test_future_evidence_cannot_establish_holder(self):
        self.obj('current-holder')['spec']['basis']['recordedAt']='2026-10-23T00:00:00Z'
        self.assertEqual(self.route()['status'],'unresolved')
    def test_stale_directory(self):self.assertEqual(self.route('2026-11-01T00:00:00Z')['status'],'unresolved')
    def test_unknown_tenure_is_preserved_but_not_routable(self):
        self.obj('current-holder')['spec']['since']=None
        validate(self.objects)
        self.assertEqual(self.route()['status'],'unresolved')
    def test_unknown_binding_date_is_not_registration_date(self):
        self.obj('successor-address')['spec']['bindings'][0]['since']=None
        validate(self.objects)
        self.assertEqual(self.route()['status'],'unresolved')
    def test_unresolved_external_holder(self):
        self.objects.pop(tuple(self.ref('successor').values()))
        self.assertEqual(self.route()['status'],'unresolved')
    def test_revoked_and_duplicate_bindings(self):
        bs=self.obj('successor-address')['spec']['bindings'];bs[0]['state']='revoked'
        self.assertEqual(self.route()['status'],'unresolved')
        bs[0]['state']='active';bs.append(dict(bs[0],id='another-address'))
        self.assertEqual(self.route()['status'],'ambiguous')
    def test_personal_identity_cannot_forward_via_holder(self):
        self.obj('personal-address')['spec']['bindings'][0]['route']='via-holder'
        with self.assertRaisesRegex(ValueError,'Personal identity'):validate(self.objects)
    def test_observations_do_not_create_subjects(self):
        unknown=json.loads((ROOT/'examples/context-personal/native/directory-observations.json').read_text())
        self.assertTrue(unknown)
        self.assertEqual(sum(o['kind']=='Agent' for o in self.objects.values()),2)
    def test_declared_contact_does_not_prove_authority(self):
        r=self.contact();self.assertEqual(r['status'],'declared-permitted')
        self.assertFalse(r['authorityVerified']);self.assertFalse(r['runtimeEnforced'])
    def test_reverse_direction_is_not_permitted(self):
        r=contact(self.objects,self.ref('coordinator-contact'),self.ref('coordinator-address'),self.ref('personal-address'),'information',AFTER)
        self.assertNotEqual(r['status'],'declared-permitted')
    def test_unselected_contact_even_with_open_book(self):
        self.obj('personal-address')['spec']['addressBook'].update(mode='open',contactRefs=[])
        self.assertEqual(self.contact()['status'],'blocked')
    def test_role_holder_does_not_inherit_personal_contact(self):
        r=contact(self.objects,self.ref('coordinator-contact'),self.ref('personal-address'),self.ref('successor-address'),'information',AFTER)
        self.assertEqual(r['status'],'blocked')
    def test_topic_and_disclosure_are_independent_limits(self):
        self.assertEqual(self.contact(intent='authorization')['status'],'blocked')
        self.assertEqual(self.contact(disclosure_refs=[self.ref('space-marina')])['status'],'blocked')
    def test_revocation(self):
        self.obj('coordinator-contact')['spec']['communication']['status']='revoked'
        self.assertEqual(self.contact()['status'],'blocked')
    def test_book_policy_cannot_be_bypassed_by_contact_allow(self):
        p=copy.deepcopy(self.obj('message-policy'));p['id']+='-deny';p['spec']['mode']='deny'
        self.objects[(p['id'],p['version'])]=p
        self.obj('personal-address')['spec']['addressBook']['policyRefs']=[pin(p)]
        self.assertEqual(self.contact()['status'],'blocked')
    def test_via_owner_does_not_send(self):
        self.obj('coordinator-contact')['spec']['proactivity']['level']='via-owner'
        self.assertEqual(self.contact()['status'],'blocked')
    def test_on_request_needs_exact_scope(self):
        s=self.obj('coordinator-contact')['spec'];s['proactivity']['level']='on-request'
        self.assertEqual(self.contact()['status'],'unresolved')
        q=dict(authorityRef=s['communication']['authorityRef'],contractRef=self.ref('coordinator-contact'),intent='information',source='Synthetic initiating instruction',recordedAt=BEFORE)
        self.assertEqual(self.contact(request=q)['status'],'declared-permitted')
        q['intent']='resources';self.assertEqual(self.contact(request=q)['status'],'unresolved')

if __name__=='__main__':unittest.main()
