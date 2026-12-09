"""Editorial runner for the original P11 scripts. Does not modify the sources."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse, json, math, os, shutil, subprocess, sys, time, hashlib
ROOT=Path(__file__).resolve().parent
PROGRAMS={
 'ct04':'00-ct04/replay.py',
 'focusing':'10-cut/focusing/reproduce.py',
 'sewing':'10-cut/sewing/replay.py',
 'geometry':'20-physical-time/geometry/replay.py',
 'optical':'20-physical-time/optical/replay.py',
 'alignment':'30-backreaction/alignment/replay.py',
 'angular':'30-backreaction/angular/replay.py',
}
def diff(a,b,path='$'):
    if isinstance(a,dict) and isinstance(b,dict):
        if a.keys()!=b.keys(): yield f'{path}: object keys differ'
        for key in sorted(a.keys()&b.keys()): yield from diff(a[key],b[key],path+'/'+key)
    elif isinstance(a,list) and isinstance(b,list):
        if len(a)!=len(b): yield f'{path}: lengths differ'
        for i,(x,y) in enumerate(zip(a,b)): yield from diff(x,y,f'{path}/{i}')
    elif isinstance(a,(float,int)) and not isinstance(a,bool) and isinstance(b,(float,int)) and not isinstance(b,bool):
        # Counts and integer labels must agree exactly.
        same=(a==b) if isinstance(a,int) and isinstance(b,int) else math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-10)
        if not same: yield f'{path}: {a!r} != {b!r}'
    elif type(a)!=type(b) or a!=b: yield f'{path}: {a!r} != {b!r}'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only',nargs='+',choices=list(PROGRAMS))
    parser.add_argument('--output-dir',type=Path)
    parser.add_argument('--timeout',type=float,default=180)
    args=parser.parse_args()
    if args.output_dir: args.output_dir.mkdir(parents=True,exist_ok=False)
    report=[]; env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
    for name in (args.only or list(PROGRAMS)):
        src=ROOT/PROGRAMS[name]; ref=src.parent/'results.json'; expected=ref.read_bytes()
        with TemporaryDirectory(prefix='p11-replay-') as tmp:
            tmp=Path(tmp); shutil.copyfile(src,tmp/src.name); shutil.copyfile(ref,tmp/ref.name)
            t0=time.monotonic()
            try:
                p=subprocess.run([sys.executable,str(tmp/src.name)],cwd=tmp,env=env,capture_output=True,timeout=args.timeout)
                out,err=p.stdout,p.stderr; returncode=p.returncode
                if returncode: status='script_failed'; problems=[f'exit status {returncode}']
                else:
                    try:
                        x,y=json.loads(expected),json.loads(out)
                        problems=list(diff(x,y)); status='exact' if out==expected else ('numeric_agreement' if not problems else 'comparison_failed')
                    except (ValueError,TypeError) as e: status='invalid_json'; problems=[str(e)]
            except subprocess.TimeoutExpired as e:
                out=e.stdout or b'';err=e.stderr or b'';returncode=None;status='timeout';problems=[f'timeout {args.timeout} seconds']
            entry={'name':name,'script':PROGRAMS[name],'status':status,'returncode':returncode,'elapsed_seconds':round(time.monotonic()-t0,3),'historical_sha256':hashlib.sha256(expected).hexdigest(),'actual_sha256':hashlib.sha256(out).hexdigest(),'difference_count':len(problems),'first_differences':problems[:15]}
            assert ref.read_bytes()==expected, 'historical result modified'
            report.append(entry)
            if args.output_dir:
                (args.output_dir/f'{name}.stdout.json').write_bytes(out)
                (args.output_dir/f'{name}.stderr.txt').write_bytes(err)
    summary=json.dumps(report,indent=2)+'\n'; print(summary,end='')
    if args.output_dir: (args.output_dir/'summary.json').write_text(summary,encoding='utf-8')
    return int(any(x['status'] not in ('exact','numeric_agreement') for x in report))
if __name__=='__main__': raise SystemExit(main())
