"""Run in the notes repository. The sibling main repository is optional."""
import hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('assertions required')
def check(h,q):
    assert q.resolve().is_relative_to(root) and hashlib.sha256(q.read_bytes()).hexdigest()==h,q
for line in (root/'SHA256SUMS').read_text().splitlines():
    h,q=line.split('  ',1)
    check(h,root/q)
e=root/'evidence'
def rows(p):return [json.loads(line) for line in p.read_text().splitlines()]
a=rows(e/'mutations.jsonl')
assert len(a)==len(set(x['name'] for x in a))==12
proof={'wrong_index','wrong_row','swapped','empty','equality','scale','duplicate'}
runtime={'orientation':'DEVICE_ORIENTATION','bypass':'DEVICE_ENDPOINTS','missing':'SCENARIO_ORDER','repeat':'SCENARIO_ORDER'}
assert set(x['name'] for x in a)==proof|set(runtime)|{'wrong_output'}
for r in a:
    key=r['name']
    s=(e/'mutations'/(key+'.log')).read_text()
    assert r['passed'] and r['old']!=r['new']
    if key in proof:
        assert r['build'] and 'has goals' in s
        if key in {'wrong_index','wrong_row','swapped','empty'}:
            assert 'verified-terminals' in s
            assert ('clause-complete' if key=='empty' else 'clause-order') in s
    elif key in runtime:
        assert r['build']==0 and r['runtime']!=0 and runtime[key] in r['detail']
    else:
        assert r['build']==r['runtime']==0 and r['delta_ka']>.27
b=next(q for q in rows(e/'baseline/mutations.jsonl') if q['name']=='wrong_index')
assert b['build']==b['runtime']==0 and b['delta_ka']>.29
steps=json.loads((e/'actions.json').read_text())['actions']
assert {r['mnemonic'] for r in steps if r['targetLabel']=='//:volt_proved' and r['exitCode']==0}>={'RattlePublish','RattleVerdict','RattleTheorem'}
sibling=root.parent/'volt'
if sibling.is_dir():
    for f in e.rglob('*'):
        if f.is_file():assert f.read_bytes()==(sibling/'evidence'/f.relative_to(e)).read_bytes(),f
    assert (root/'experiments'/'mutations.py').read_bytes()==(sibling/'validation'/'mutations.py').read_bytes()
print('12 controls. 7 proof rejections, 4 runtime rejections, 1 external detection.')
