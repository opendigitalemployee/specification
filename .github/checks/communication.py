"""Structural communication resolution for an explicitly pinned snapshot.

Never sends, discovers remote identities, authenticates consent or grants access.
"""
from datetime import datetime

def key(ref):return ref['objectId'],ref['version']
def pin(obj):return {'objectId':obj['id'],'version':obj['version']}
def at(value):
    d=datetime.fromisoformat(value.replace('Z','+00:00'))
    if d.tzinfo is None:raise ValueError('Communication time requires timezone')
    return d
def require(ok,message):
    if not ok:raise ValueError(message)
def during(record,when):
    return bool(record.get('since')) and at(record['since'])<=when and (record.get('until') is None or when<at(record['until']))
def window(record):
    if record.get('since') and record.get('until'):
        require(at(record['since'])<at(record['until']),'Empty or reversed communication interval')
def established(record,when=None):
    return record['basis']['kind'] in ('stated','observed') and (when is None or at(record['basis']['recordedAt'])<=when)

def validate(objects):
    def get(ref,kinds):
        obj=objects.get(key(ref))
        if obj:require(obj['kind'] in kinds,'Communication reference has wrong kind')
        return obj
    for obj in objects.values():
        s=obj['spec'];kind=obj['kind']
        if kind=='Space':
            for m in s['memberships']:window(m)
            if 'directory' in s:
                d=s['directory'];require(at(d['asOf'])<at(d['validUntil']),'Directory freshness interval is empty')
            for ref in s.get('roleRefs',[]):
                role=get(ref,['Role'])
                if role:require(role['spec'].get('spaceRef')==pin(obj),'Space role belongs elsewhere')
            for ref in s.get('assignmentRefs',[]):
                a=get(ref,['Assignment'])
                if a:require(a['spec']['spaceRef']==pin(obj),'Assignment indexed by wrong Space')
        elif kind=='Role' and obj['layer']=='environment':
            require('spaceRef' in s and 'accountableToRef' in s,'Contextual Role requires Space and accountability')
        elif kind=='Assignment':
            window(s);role=get(s['roleRef'],['Role'])
            if role:require(role['spec'].get('spaceRef')==s['spaceRef'],'Assignment Role/Space mismatch')
            if s['status']=='ended':require(s['until'] is not None,'Ended assignment needs an end')
        elif kind=='Identity':
            t=s['target'];ids=[b['id'] for b in s['bindings']]
            require(len(ids)==len(set(ids)),'Duplicate binding id')
            if s['identityKind']=='personal':get(t['subjectRef'],['Agent','Party','Organization'])
            else:
                role=get(t['roleRef'],['Role'])
                if role:require(role['spec'].get('spaceRef')==t['spaceRef'],'Role identity context mismatch')
            for b in s['bindings']:
                window(b);c=get(b['connectionRef'],['Connection'])
                if c:require('communication' in c['spec'],'Binding needs a communication channel')
                require(b['route']!='via-holder' or s['identityKind']=='role','Personal identity cannot forward via holder')
            book=s.get('addressBook')
            if book:
                if book['mode']=='approval':require('approverRef' in book,'Approval address book needs approver')
                if book['mode']=='open':require(book.get('policyRefs'),'Open address book needs delegated limits')
                for ref in book['contactRefs']:
                    c=get(ref,['InteractionContract'])
                    if c:require(c['spec'].get('communication',{}).get('senderRef')==pin(obj),'Foreign contact in personal address book')
        elif kind=='InteractionContract' and 'communication' in s:
            c=s['communication'];window(c)
            require('channelRef' in s and s.get('policyRefs'),'Contact requires channel and policy')
            require(s.get('proactivity',{}).get('level') in ('direct','on-request','via-owner'),'Contact requires explicit initiative mode')
            members=[p['participantRef'] for p in s['participants']]
            require(c['senderRef'] in members and c['recipientRef'] in members,'Contact endpoints absent from participants')

def route(objects,identity_ref,space_ref,channel_ref,as_of):
    """Return a route claim or an explicit unresolved/ambiguous result; no delivery."""
    when=at(as_of)
    def fail(reason,status='unresolved'):return {'status':status,'reason':reason,'asOf':as_of}
    space=objects.get(key(space_ref));ident=objects.get(key(identity_ref));channel=objects.get(key(channel_ref))
    if not space or not ident or not channel:return fail('External or missing route dependency')
    if space['kind']!='Space' or ident['kind']!='Identity' or channel['kind']!='Connection':return fail('Wrong route kind')
    d=space['spec'].get('directory')
    if not d or not at(d['asOf'])<=when<at(d['validUntil']):return fail('Directory not current for requested time')
    if identity_ref not in d['identityRefs']:return fail('Identity not published in selected directory')
    if 'communication' not in channel['spec']:return fail('Connection is not a communication channel')
    s=ident['spec'];holder=None;assignment=None
    if s['identityKind']=='role':
        t=s['target'];rs=objects.get(key(t['spaceRef']))
        if not rs:return fail('Role Space unresolved')
        rd=rs['spec'].get('directory')
        if not rd or not at(rd['asOf'])<=when<at(rd['validUntil']):return fail('Role Space directory not current for requested time')
        candidates=[]
        for ref in rs['spec'].get('assignmentRefs',[]):
            obj=objects.get(key(ref))
            if not obj:return fail('Assignment dependency unresolved')
            a=obj['spec']
            if a['roleRef']==t['roleRef'] and a['spaceRef']==t['spaceRef'] and a['status'] in ('active','ended','disputed') and a['since'] is None and (a['until'] is None or when<at(a['until'])):
                return fail('Assignment start is unknown')
            if a['roleRef']==t['roleRef'] and a['spaceRef']==t['spaceRef'] and during(a,when):
                if a['status']=='disputed' or not established(a,when):return fail('Assignment is not established')
                if a['status'] in ('active','ended'):candidates.append(obj)
        if len(candidates)!=1:return fail('No unique current role holder','ambiguous' if candidates else 'unresolved')
        assignment=pin(candidates[0]);holder=candidates[0]['spec']['holderRef']
    else:holder=s['target']['subjectRef']
    if key(holder) not in objects:return fail('Holder dependency unresolved')
    if any(b['connectionRef']==channel_ref and b['state']=='active' and b['since'] is None and (b['until'] is None or when<at(b['until'])) for b in s['bindings']):return fail('Binding start is unknown')
    bs=[b for b in s['bindings'] if b['connectionRef']==channel_ref and b['state']=='active' and during(b,when) and established(b,when)]
    if len(bs)!=1:return fail('No unique active binding','ambiguous' if bs else 'unresolved')
    b=bs[0];via=None
    if b['route']=='via-holder':
        found=[]
        for ref in d['identityRefs']:
            i=objects.get(key(ref))
            if not i:return fail('Directory identity dependency unresolved')
            if i['spec']['identityKind']=='personal' and i['spec']['target']['subjectRef']==holder:
                for pb in i['spec']['bindings']:
                    if pb['connectionRef']==channel_ref and pb['state']=='active' and pb['since'] is None and (pb['until'] is None or when<at(pb['until'])):return fail('Holder binding start is unknown')
                    if pb['route']=='direct' and pb['connectionRef']==channel_ref and pb['state']=='active' and during(pb,when) and established(pb,when):found.append((ref,pb))
        if len(found)!=1:return fail('No unique personal holder binding','ambiguous' if found else 'unresolved')
        via,b=found[0]
    return {'status':'resolved','asOf':as_of,'directoryRef':space_ref,'identityRef':identity_ref,
            'assignmentRef':assignment,'holderRef':holder,'channelRef':channel_ref,'bindingId':b['id'],
            'viaPersonalIdentityRef':via,'address':b.get('address'),'nativeId':b.get('nativeId'),
            'runtimeVerified':False,'permissionGranted':False}

def contact(objects,contract_ref,sender_ref,recipient_ref,intent,as_of,disclosure_refs=(),request=None):
    """Check declared outbound permission only, independently of resolving an address."""
    def answer(status,reason):return {'status':status,'reason':reason,'authorityVerified':False,'runtimeEnforced':False}
    c=objects.get(key(contract_ref));sender=objects.get(key(sender_ref))
    if not c or not sender:return answer('unresolved','Contact dependency missing')
    if c['kind']!='InteractionContract' or sender['kind']!='Identity':return answer('unresolved','Wrong contact dependency kind')
    s=c['spec'];r=s.get('communication');book=sender['spec'].get('addressBook')
    if not r or not book:return answer('unresolved','Contact or personal book not declared')
    when=at(as_of)
    if not established(book,when):return answer('unresolved','Address book basis not established at requested time')
    if contract_ref not in book['contactRefs']:return answer('blocked','Contact is not selected; book mode does not grant contact')
    if r['senderRef']!=sender_ref or r['recipientRef']!=recipient_ref:return answer('blocked','Contact direction differs')
    if r['status']!='active' or not during(r,when) or not established(r,when):return answer('blocked','Contact inactive, expired or unestablished')
    if key(r['authorityRef']) not in objects:return answer('unresolved','Grant authority unresolved')
    if intent not in s['allowedIntent']:return answer('blocked','Intent outside contract')
    if any(ref not in r['allowedDisclosureRefs'] for ref in disclosure_refs):return answer('blocked','Disclosure outside explicit contract scope')
    if any(key(ref) not in objects for ref in disclosure_refs):return answer('unresolved','Disclosure dependency unresolved')
    for ref in s.get('policyRefs',[])+book.get('policyRefs',[]):
        policy=objects.get(key(ref))
        if not policy:return answer('unresolved','Policy dependency missing')
        if policy['spec']['mode']=='deny':return answer('blocked','Deny policy applies')
        if policy['spec']['mode']=='approval-required':return answer('unresolved','Additional policy approval must be established')
    mode=s.get('proactivity',{}).get('level')
    if mode=='via-owner':return answer('blocked','Propose contact to authority; no direct send')
    if mode=='on-request':
        if not request or request.get('authorityRef')!=r['authorityRef'] or request.get('contractRef')!=contract_ref or request.get('intent')!=intent or not request.get('source') or not request.get('recordedAt') or at(request['recordedAt'])>at(as_of):return answer('unresolved','Specific scoped initiating request missing')
    elif mode!='direct':return answer('unresolved','Initiative level unknown')
    return answer('declared-permitted','Declared contract and scope match; truth, content and enforcement require review')

if __name__=='__main__':
    import argparse,json
    from pathlib import Path
    from package_contract import check,read
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package',type=Path);parser.add_argument('--query',type=Path,required=True)
    parser.add_argument('--standard-root',type=Path,default=Path(__file__).resolve().parents[2])
    args=parser.parse_args();check(args.package,args.standard_root)
    manifest=read(args.package/'manifest.json')
    objects={key(pin(o)):o for item in manifest['objects'] for o in [read(args.package/item['path'])]}
    q=read(args.query)
    result={'route':route(objects,q['identityRef'],q['spaceRef'],q['channelRef'],q['asOf']),
            'messagesSent':0,'authorityVerified':False,'runtimeVerified':False}
    if 'contactRef' in q:
        c=objects.get(key(q['contactRef']))
        require(c is not None and 'communication' in c['spec'],'Unknown directed contact')
        s=c['spec'];require(s['channelRef']==q['channelRef'],'Query and contact channels differ')
        sender=s['communication']['senderRef']
        result['senderRoute']=route(objects,sender,q['spaceRef'],q['channelRef'],q['asOf'])
        result['contact']=contact(objects,q['contactRef'],sender,q['identityRef'],q['intent'],q['asOf'],q.get('disclosureRefs',[]),q.get('initiatingRequest'))
    print(json.dumps(result,ensure_ascii=False,indent=2))
