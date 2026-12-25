"""Reuse Phase 1 pipeline; execute revised features and prespecified sensitivities."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('OMP_NUM_THREADS','1');os.environ.setdefault('MPLCONFIGDIR','/tmp/nckh2027-matplotlib')
import sys,json,hashlib,time,traceback,argparse
from pathlib import Path
from datetime import datetime,timezone
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent;OUT=ROOT/'outputs/regularization_feature_engineering_phase2'
sys.path.insert(0,str(ROOT/'src'));sys.path.insert(0,str(HERE))
from data_pipeline import prepare,sha256,write_json
from design import review,audit
from modeling import evaluate,make_sets
import numpy as np
import pandas as pd

def main():
    global OUT
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=OUT)
    OUT=parser.parse_args().output.resolve()
    assert not OUT.is_relative_to((ROOT.parent/'original_data_process').resolve())
    assert OUT!=(ROOT/'outputs/regularization_feature_engineering').resolve()
    OUT.mkdir(parents=True,exist_ok=True);(OUT/'logs').mkdir(exist_ok=True)
    started=time.time();logfile=(OUT/'logs/execution.log').open('a',buffering=1)
    def log(message):
        line=f'{datetime.now(timezone.utc).isoformat()} {message}';print(line,flush=True);print(line,file=logfile)
    baseline=ROOT/'outputs/regularization_feature_engineering'
    preserved={str(p.relative_to(baseline)):sha256(p) for p in baseline.rglob('*') if p.is_file()}
    original=ROOT.parent/'original_data_process';original_hashes={str(p.relative_to(original)):sha256(p) for p in original.rglob('*') if p.is_file()}
    cfg=json.loads((HERE/'config.json').read_text())
    log('START Phase 2; preserve Phase 1 outputs and original snapshot')
    aligned,X,dictionary,design_controls,moderators,audit1=prepare(ROOT,OUT)
    X,reviewed,mandatory,spec=review(aligned,X,dictionary,design_controls,moderators,ROOT,OUT)
    aligned=audit(aligned,X,ROOT,OUT)
    lock=dict(features_sha256=hashlib.sha256(X.to_csv(index=False).encode()).hexdigest(),sample_sha256=hashlib.sha256(aligned[['province_id','treatment_year','treatment','outcome']].to_csv(index=False).encode()).hexdigest(),mandatory=mandatory,moderators=moderators,numerical_configuration={k:v for k,v in cfg.items() if k!='recommendation_rule'},model_source_sha256=sha256(HERE/'modeling.py'))
    lockfile=OUT/'evaluation_lock.json'
    if lockfile.exists() and json.loads(lockfile.read_text())!=lock:
        raise RuntimeError('Cached experiments use a different sample/features/model configuration. Use --output with a new directory.')
    write_json(lockfile,lock)
    reviewed.to_csv(OUT/'data_dictionary.csv',index=False)
    aligned.to_csv(OUT/'aligned_dataset_phase2.csv',index=False);X.to_csv(OUT/'candidate_features_phase2.csv',index=False);X.to_csv(OUT/'candidate_features_unimputed.csv',index=False)
    (OUT/'frozen_config.json').write_text(json.dumps(cfg,indent=2))
    from interpretation import build_dags
    build_dags(OUT,reviewed,spec)
    cases=[('primary',np.ones(len(aligned),dtype=bool),.6,None),('no_preliminary',aligned.outcome_preliminary.ne(1).to_numpy(),.6,None),('no_growth_discrepancies',((aligned.outcome-aligned.outcome_from_levels).abs()<=5).to_numpy(),.6,None),('no_flagged_treatment_outcome_breaks',~aligned.target_treatment_break_flag.to_numpy(),.6,None),('missingness_40pct',np.ones(len(aligned),dtype=bool),.4,None),('missingness_80pct',np.ones(len(aligned),dtype=bool),.8,None)]
    summaries=[]
    for name,mask,threshold,splits in cases:
        folder=OUT/name;folder.mkdir(exist_ok=True)
        A=aligned.loc[mask].reset_index(drop=True);F=X.loc[mask].reset_index(drop=True)
        config=dict(cfg,max_missing_fraction=threshold)
        if (folder/'completed.json').exists():
            log(f'Reuse completed {name}');continue
        log(f'CASE {name}: n={len(A)}, p candidates={F.shape[1]}')
        details,folds,preproc,dml,cf=evaluate(A,F,config,mandatory,moderators,folder,log)
        write_json(folder/'evaluation_state.json',dict(details=details,fold_selections=folds,preprocessing=preproc,config=config))
        write_json(folder/'completed.json',dict(case=name,n=len(A),seconds=time.time()-started))
    temporal=OUT/'temporal_holdout';temporal.mkdir(exist_ok=True)
    if not (temporal/'completed.json').exists():
        tr=np.flatnonzero(aligned.treatment_year.le(2020));te=np.flatnonzero(aligned.treatment_year.ge(2022))
        assert aligned.outcome_year.iloc[tr].max()<aligned.outcome_year.iloc[te].min()
        log(f'CASE temporal_holdout: train={len(tr)}, test={len(te)}, embargo t=2021')
        details,folds,preproc,_,_=evaluate(aligned,X,dict(cfg,outer_folds=1),mandatory,moderators,temporal,log,outer_splits=[(tr,te)])
        write_json(temporal/'evaluation_state.json',dict(details=details,fold_selections=folds,preprocessing=preproc,train_rows=tr.tolist(),test_rows=te.tolist(),embargo_year=2021))
        write_json(temporal/'completed.json',dict(case='temporal_holdout',n=len(te),train_n=len(tr)))
    log('All primary/sensitivity experiments complete; finalize artifacts')
    from analysis import finalize
    finalize(ROOT,HERE,OUT,aligned,X,reviewed,mandatory,moderators,cfg,spec)
    assert preserved=={str(p.relative_to(baseline)):sha256(p) for p in baseline.rglob('*') if p.is_file()},'Phase 1 changed'
    assert original_hashes=={str(p.relative_to(original)):sha256(p) for p in original.rglob('*') if p.is_file()},'Original changed'
    write_json(OUT/'run_manifest.json',dict(status='COMPLETE',seconds=time.time()-started,phase1_sha256=preserved,original_sha256=original_hashes,phase1_unchanged=True,original_unchanged=True,reference_v1_sha256=sha256(ROOT.parent/'reports/archive/feature_engineering_report_v1.pdf'),source_sha256={p.name:sha256(p) for p in HERE.glob('*.py')},config=cfg,input_sha256={p.name:sha256(p) for p in (ROOT/'data/input').glob('*.csv')},evaluation_lock=lock))
    log('COMPLETE Phase 2; original and Phase 1 preserved')

if __name__=='__main__':main()
