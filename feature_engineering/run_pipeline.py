#!/usr/bin/env python3
"""Run the six prespecified experiments without writing into the original snapshot."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
os.environ.setdefault('MPLCONFIGDIR','/tmp/nckh2027-matplotlib')
from pathlib import Path
import argparse
import sys
import json
import time
import traceback
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'src'))
from data_pipeline import prepare,sha256,write_json
from dag import initialize
from modeling import evaluate,make_sets

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=ROOT/'outputs/regularization_feature_engineering')
    args=parser.parse_args()
    out=args.output.resolve()
    original=ROOT.parent/'original_data_process'
    assert not out.is_relative_to(original.resolve())
    out.mkdir(parents=True,exist_ok=True)
    (out/'logs').mkdir(exist_ok=True)
    cfg=json.loads((ROOT/'config.json').read_text())
    original_hashes={str(p.relative_to(original)):sha256(p) for p in original.rglob('*') if p.is_file()}
    started=time.time()
    logfile=(out/'logs/execution.log').open('w',buffering=1)
    def log(msg):
        line=f'{datetime.now(timezone.utc).isoformat()} {msg}'
        print(line,flush=True);print(line,file=logfile,flush=True)
    try:
        log('START: copied-input audit and deterministic temporal construction')
        aligned,X,dictionary,mandatory,moderators,audit=prepare(ROOT,out)
        initialize(out)
        log(f'Initial DAG saved before selection; {len(aligned)} rows, {X.shape[1]} candidate columns')
        details,folds,preprocessing,dml,cf=evaluate(aligned,X,cfg,mandatory,moderators,out,log)
        log('Six experiments finished for both seeds. Final full-sample refit for handoff only.')
        final_sets,final_details=make_sets(X,aligned.outcome.to_numpy(),aligned.treatment.to_numpy(),aligned.province_id.to_numpy(),cfg,cfg['seeds'][0],mandatory,moderators)
        write_json(out/'evaluation_state.json',dict(details=details,fold_selections=folds,preprocessing=preprocessing,final_sets=final_sets,final_details=final_details))
        # Delivery can be rerun separately without repeating experiments.
        from delivery import deliver
        deliver(ROOT,out,aligned,X,dictionary,mandatory,moderators,audit,cfg,details,folds,preprocessing,final_sets,final_details,dml,cf)
        current_hashes={str(p.relative_to(original)):sha256(p) for p in original.rglob('*') if p.is_file()}
        assert current_hashes==original_hashes,'Original snapshot changed during execution'
        import subprocess
        import platform
        try:
            git_head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True,stderr=subprocess.DEVNULL).strip()
            git_dirty=bool(subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True,stderr=subprocess.DEVNULL).strip())
        except (subprocess.CalledProcessError,FileNotFoundError):
            git_head=None;git_dirty=None  # Source ZIP has no Git history.
        manifest=dict(started_utc=datetime.fromtimestamp(started,timezone.utc).isoformat(),completed_utc=datetime.now(timezone.utc).isoformat(),seconds=time.time()-started,python=sys.version,platform=platform.platform(),git_head=git_head,git_dirty=git_dirty,config=cfg,original_snapshot_sha256=original_hashes,input_sha256={p.name:sha256(p) for p in (ROOT/'data/input').glob('*.csv')},source_sha256={str(p.relative_to(ROOT)):sha256(p) for p in ROOT.glob('src/*.py')},reference_pdf_sha256={p.name:sha256(p) for p in (ROOT/'references/papers').glob('*.pdf')},original_snapshot_unchanged=True,external_data_uploaded=False)
        write_json(out/'run_manifest.json',manifest)
        log(f'COMPLETE: {time.time()-started:.1f}s; original snapshot unchanged')
    except Exception:
        log(traceback.format_exc())
        raise
    finally:
        logfile.close()

if __name__=='__main__':main()
