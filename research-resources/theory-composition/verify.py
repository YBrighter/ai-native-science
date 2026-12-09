"""EO01 local reproduction wrapper; never modifies source or saved result files."""
import argparse, hashlib, json, os, pathlib, subprocess, sys, tempfile, shutil
R=pathlib.Path(__file__).resolve().parent

def check_sources(prefixes=None):
    m=json.loads((R/'SOURCE-MAP.json').read_text())
    rows=[row for row in m['files'] if prefixes is None or row['path'].startswith(prefixes)]
    for row in rows:
        p=R/row['path']; b=p.read_bytes()
        assert len(b)==row['bytes'] and hashlib.sha256(b).hexdigest()==row['sha256'],row['path']
    return len(rows)

def run(script,expected,args=(),generated=None):
    env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
    src=R/script; ref=(R/expected).read_bytes()
    with tempfile.TemporaryDirectory(prefix='eo01-') as t:
        p=pathlib.Path(t)/src.name; shutil.copyfile(src,p)
        job=subprocess.run([sys.executable,str(p),*map(str,args)],cwd=t,env=env,check=True,capture_output=True,timeout=180)
        got=(pathlib.Path(t)/generated).read_bytes() if generated else job.stdout
    a,b=json.loads(got),json.loads(ref)
    return {'script':script,'exit':0,'json_equal':a==b,'byte_equal':got==ref,'output_sha256':hashlib.sha256(got).hexdigest(),'expected_sha256':hashlib.sha256(ref).hexdigest()}

def main():
    p=argparse.ArgumentParser(); modes=p.add_mutually_exclusive_group(required=True)
    for mode in ['sources-only','initial','dependency','observed','all']:modes.add_argument('--'+mode,action='store_true')
    a=p.parse_args()
    prefixes=('initial/',) if a.initial else ('dependencies/',) if a.dependency else ('initial/','observed/') if a.observed else None
    report={'source_members_verified':check_sources(prefixes),'checks':[]}
    if a.initial or a.all:
        for d,script,out in [('P11_CQ81_common_flavor_vacuum_v1','replay.py','results.json'),('P11_CQ84_quantum_modified_chiral_scale_parent_v1','replay.py','results.json'),('P11_CQ9_second_layer_scientific_development_v1','replay_parent.py','parent_results.json')]:
            base='initial/'+d+'/'; report['checks'].append(run(base+script,base+out,generated=out))
    if a.dependency or a.all:
        base='dependencies/unification/';report['checks'].append(run(base+'replay.py',base+'results.json',generated='results.json'))
    if a.observed or a.all:
        for script,result in [('KU03/check_science.py','KU03/science_results.json'),('KU04/recheck.py','KU04/recheck_results.json')]:
            report['checks'].append(run('observed/'+script,'observed/'+result,[R/'initial']))
    print(json.dumps(report,indent=2));return 0 if all(c['json_equal'] for c in report['checks']) else 1
if __name__=='__main__':sys.exit(main())
