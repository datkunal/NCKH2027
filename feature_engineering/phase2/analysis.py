"""Paired cluster diagnostics, pure selection summaries and frozen handoff."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.impute import SimpleImputer
from data_pipeline import write_json
from modeling import make_sets,jaccard_stability,dml_estimate,calibration

def summarize(folder):
    state=json.loads((folder/'evaluation_state.json').read_text());rows=[]
    for model,file,offset in [('DML','dml_results.csv',1),('CF','causal_forest_results.csv',4)]:
        table=pd.read_csv(folder/file)
        for j,method in enumerate(['full','lasso','elastic_net']):
            a=table[table.feature_set.eq(method)];r=a.iloc[0]
            rows.append(dict(experiment=f'E{offset+j}',model=model,feature_set=method,n=int(r.n),mean_p=float(np.mean([len(s['sets'][method]) for s in state['details']])),outcome_rmse=a.outcome_rmse.mean(),outcome_mae=a.outcome_mae.mean(),treatment_rmse=a.treatment_rmse.mean(),treatment_mae=a.treatment_mae.mean(),r_loss=a.r_loss.mean(),r_loss_seed_sd=a.r_loss.std(),slope_seed1=r.estimate,slope_seed2=a.iloc[-1].estimate,se_seed1=r.standard_error,ci_low=r.ci_low,ci_high=r.ci_high,residual_treatment_sd=a.residual_treatment_sd.mean(),calibration=a.calibration_slope.mean() if 'calibration_slope' in a else np.nan))
    frame=pd.DataFrame(rows);frame.to_csv(folder/'experiment_comparison.csv',index=False,na_rep='NA')
    return frame

def paired_loss(out):
    p=pd.read_csv(out/'primary/oof_predictions.csv');rows=[];rng=np.random.default_rng(20261225)
    for model,col in [('DML','dml_training_slope'),('CF','cf_partial_slope')]:
        a=p.copy();a['loss']=(a.reference_outcome_residual-a[col]*a.reference_treatment_residual)**2
        wide=a.groupby(['province_id','row_id','feature_set']).loss.mean().unstack('feature_set').reset_index()
        cluster=wide.groupby('province_id')[['full','lasso','elastic_net']].sum();counts=wide.groupby('province_id').size().to_numpy()
        indices=rng.integers(0,len(cluster),size=(2000,len(cluster)))
        base=cluster['full'].to_numpy();baseboot=base[indices].sum(axis=1)/counts[indices].sum(axis=1)
        for method in ['lasso','elastic_net']:
            delta=(cluster[method]-cluster['full']).to_numpy()
            boot=delta[indices].sum(axis=1)/counts[indices].sum(axis=1)
            estimate=delta.sum()/counts.sum();relative=estimate/(base.sum()/counts.sum())
            rows.append(dict(model=model,feature_set=method,paired_loss_difference=estimate,relative_difference=relative,ci_low=float(np.quantile(boot,.025)),ci_high=float(np.quantile(boot,.975)),relative_ci_low=float(np.quantile(boot/baseboot,.025)),relative_ci_high=float(np.quantile(boot/baseboot,.975)),clusters=len(cluster),bootstrap_resamples=2000,uncertainty_scope='conditional on fixed OOF predictions; averages two seeds before province resampling; does NOT refit selection/preprocessing/nuisances/forest or cover between-province/common shocks',formal_noninferiority=False))
    result=pd.DataFrame(rows);result.to_csv(out/'paired_r_loss.csv',index=False)
    return result

def calibration_investigation(out):
    p=pd.read_csv(out/'primary/oof_predictions.csv');fold=pd.read_csv(out/'primary/fold_assignments.csv')[['seed','row_id','fold']]
    p=p.merge(fold,on=['seed','row_id'],validate='many_to_one');rows=[]
    for (seed,method),a in p.groupby(['seed','feature_set']):
        u=a.reference_outcome_residual.to_numpy();v=a.reference_treatment_residual.to_numpy();tau=a.cf_partial_slope.to_numpy()
        Z=np.column_stack([v,v*(tau-tau.mean())]);fit=sm.OLS(u,Z).fit(cov_type='cluster',cov_kwds={'groups':a.province_id,'use_correction':True})
        good=abs(v)>1e-10
        wls=sm.WLS(u[good]/v[good],np.column_stack([np.ones(good.sum()),tau[good]-tau.mean()]),weights=v[good]**2).fit()
        np.testing.assert_allclose(fit.params,wls.params,rtol=1e-9,atol=1e-9)
        within=tau-a.groupby('fold').cf_partial_slope.transform('mean').to_numpy()
        dummy=pd.get_dummies(a.fold,drop_first=True,dtype=float).to_numpy()
        z2=np.column_stack([v,v*within,dummy,dummy*v[:,None]])
        adjusted=sm.OLS(u,z2).fit(cov_type='cluster',cov_kwds={'groups':a.province_id,'use_correction':True})
        between=float(np.var(a.groupby('fold').cf_partial_slope.transform('mean')))
        rows.append(dict(seed=seed,feature_set=method,original_calibration=fit.params[1],original_se=fit.bse[1],original_ci_low=fit.conf_int()[1,0],original_ci_high=fit.conf_int()[1,1],within_fold_calibration=adjusted.params[1],within_fold_se=adjusted.bse[1],between_fold_tau_variance=between,total_tau_variance=float(np.var(tau)),wls_equivalence_max_error=float(np.max(abs(wls.params-fit.params))),conclusion='Original estimator matches independently weighted regression. Within-fold/fold-by-residual adjustment is diagnostic only, not forest tuning or proof of causal heterogeneity.'))
    pd.DataFrame(rows).to_csv(out/'cf_calibration_investigation.csv',index=False)
    p['residual_square']=p.treatment_residual**2
    for label,keys in [('province',['seed','feature_set','province_id']),('year',['seed','feature_set','treatment_year'])]:
        p.groupby(keys).agg(n=('treatment','size'),treatment_min=('treatment','min'),treatment_max=('treatment','max'),treatment_sd=('treatment','std'),residual_sd=('treatment_residual','std'),residual_second_moment=('residual_square','mean')).reset_index().to_csv(out/f'overlap_by_{label}.csv',index=False)

def finalize(root,here,out,A,X,reviewed,mandatory,moderators,cfg,spec):
    cfg=dict(cfg,recommendation_rule='protected_core_compact_tradeoff_with_full_alternative')
    write_json(out/'frozen_config.json',cfg)
    summaries=[];fold_metrics=[]
    for folder in sorted(out.iterdir()):
        if folder.is_dir() and (folder/'completed.json').exists():
            a=summarize(folder);a['scenario']=folder.name;summaries.append(a)
            predictions=pd.read_csv(folder/'oof_predictions.csv')
            assignments=pd.read_csv(folder/'fold_assignments.csv')[['seed','row_id','fold']]
            predictions=predictions.merge(assignments,on=['seed','row_id'],validate='many_to_one')
            rows=[]
            for (seed,fold,method),g in predictions.groupby(['seed','fold','feature_set']):
                u=g.outcome_residual.to_numpy();v=g.treatment_residual.to_numpy()
                common=dict(scenario=folder.name,seed=seed,fold=fold,feature_set=method,n=len(g),outcome_rmse=float(np.sqrt(np.mean(u*u))),outcome_mae=float(np.mean(abs(u))),treatment_rmse=float(np.sqrt(np.mean(v*v))),treatment_mae=float(np.mean(abs(v))),residual_treatment_second_moment=float(np.mean(v*v)))
                estimate=dml_estimate(u,v,g.province_id.to_numpy())
                cal=calibration(g.reference_outcome_residual.to_numpy(),g.reference_treatment_residual.to_numpy(),g.cf_partial_slope.to_numpy(),g.province_id.to_numpy())
                rows.append(dict(**common,model='DML',r_loss=float(np.mean((g.reference_outcome_residual-g.dml_training_slope*g.reference_treatment_residual)**2)),**estimate))
                rows.append(dict(**common,model='CF',r_loss=float(np.mean((g.reference_outcome_residual-g.cf_partial_slope*g.reference_treatment_residual)**2)),estimate=float(g.cf_partial_slope.mean()),standard_error=np.nan,ci_low=np.nan,ci_high=np.nan,**cal))
            pd.DataFrame(rows).to_csv(folder/'metrics_by_seed_fold.csv',index=False,na_rep='NA');fold_metrics.extend(rows)
    allresults=pd.concat(summaries,ignore_index=True);allresults.to_csv(out/'sensitivity_results.csv',index=False,na_rep='NA')
    pd.DataFrame(fold_metrics).to_csv(out/'metrics_by_seed_fold.csv',index=False,na_rep='NA')
    primary=allresults[allresults.scenario.eq('primary')].copy().drop(columns='scenario')
    primary.to_csv(out/'experiment_comparison.csv',index=False,na_rep='NA')
    paired=paired_loss(out);calibration_investigation(out)
    state=json.loads((out/'primary/evaluation_state.json').read_text())
    final_sets,final_details=make_sets(X,A.outcome.to_numpy(),A.treatment.to_numpy(),A.province_id.to_numpy(),cfg,cfg['seeds'][0],mandatory,moderators)
    frequency=[];stability=[]
    forced=set(mandatory)|set(moderators)
    for method in ['lasso','elastic_net']:
        sets_by_task={task:[set(s['details'][method][task]['selected']) for s in state['details']] for task in ['outcome','treatment']}
        sets_by_task['union']=[a|b for a,b in zip(sets_by_task['outcome'],sets_by_task['treatment'])]
        for task,sets in sets_by_task.items():
            stability.append(dict(method=method,task=task,pure_jaccard=jaccard_stability(sets),pure_unforced_jaccard=jaccard_stability([s-forced for s in sets]),mean_selected=float(np.mean([len(s) for s in sets])),pair_count=len(sets)*(len(sets)-1)//2))
        for r in reviewed.itertuples():
            n=r.feature_name
            frequency.append(dict(method=method,feature_name=n,outcome_frequency=np.mean([n in s for s in sets_by_task['outcome']]),treatment_frequency=np.mean([n in s for s in sets_by_task['treatment']]),pure_union_frequency=np.mean([n in s for s in sets_by_task['union']]),forced_design=r.mandatory_design,forced_economic_assumed=r.mandatory_economic_assumed,prespecified_moderator=r.prespecified_moderator,final_selected_outcome=n in final_details[method]['outcome']['selected'],final_selected_treatment=n in final_details[method]['treatment']['selected'],final_retained=n in final_sets[method]))
    pd.DataFrame(stability).to_csv(out/'pure_selection_stability.csv',index=False)
    frequency=pd.DataFrame(frequency);frequency.to_csv(out/'selection_frequency.csv',index=False)
    # Decision uses the frozen rule, not effect signs, CIs or p-values.
    candidates=[];tradeoffs=[]
    for method in ['lasso','elastic_net']:
        rel=[]
        for model in ['DML','CF']:
            table=primary[primary.model.eq(model)].set_index('feature_set');rel.append(table.loc[method,'r_loss']/table.loc['full','r_loss']-1)
        reduction=1-len(final_sets[method])/len(final_sets['full'])
        for tolerance in spec['tradeoff']['relative_loss_tolerances']:
            tradeoffs.append(dict(feature_set=method,tolerance=tolerance,dml_relative_r_loss=rel[0],cf_relative_r_loss=rel[1],dimension_reduction=reduction,meets_mean_rule=bool(max(rel)<=tolerance and reduction>=.30),formal_noninferiority=False))
        if max(rel)<=.02 and reduction>=.30:candidates.append(method)
    chosen=min(candidates,key=lambda m:len(final_sets[m])) if candidates else 'full'
    pd.DataFrame(tradeoffs).to_csv(out/'tradeoff_tolerances.csv',index=False)
    manifest=dict(version='phase2_v2',recommended=chosen,recommendation_status='PROVISIONAL compact primary procedure; no unique robust winner across temporal sensitivity. Protected core and tolerance require mentor confirmation.',feature_sets=final_sets,mandatory_controls=mandatory,mandatory_economic_confirmed=[],mandatory_economic_assumed=spec['mandatory_economic_assumed'],mandatory_design_controls=spec['mandatory_design_controls'],potential_moderators=moderators,final_nuisance_selections={m:{task:v['selected'] for task,v in targets.items()} for m,targets in final_details.items()},final_hyperparameters={m:{task:v['hyperparameters'] for task,v in targets.items()} for m,targets in final_details.items()},protected_penalty_policy=spec['penalty_policy'],quarantined=spec['quarantined'],selection_evaluation='procedure-level nested evaluation; no independent evaluation of full-sample frozen list',config=cfg)
    write_json(out/'selected_features.json',manifest)
    write_json(out/'final_refit_details.json',final_details)
    ids=A[['province_id','province_name','region','covariate_year','treatment_year','outcome_year','treatment','outcome']].copy()
    for col in ['covariate_year','treatment_year','outcome_year']:ids[col]=ids[col].astype(int)
    preprocessing={}
    for method,cols in final_sets.items():
        raw=X[cols];imp=SimpleImputer(strategy='median',keep_empty_features=True);z=imp.fit_transform(raw)
        pd.concat([ids,raw],axis=1).to_csv(out/f'{method}_before_imputation.csv',index=False)
        pd.concat([ids,pd.DataFrame(z,columns=cols)],axis=1).to_csv(out/f'{method}_exploratory_refit.csv',index=False)
        preprocessing[method]=dict(columns=cols,median=imp.statistics_.tolist(),scope='full sample handoff only; refit within training for any reevaluation')
    (out/'engineered_dataset.csv').write_bytes((out/f'{chosen}_exploratory_refit.csv').read_bytes())
    (out/'engineered_dataset_before_imputation.csv').write_bytes((out/f'{chosen}_before_imputation.csv').read_bytes())
    write_json(out/'preprocessing_configuration.json',dict(version='phase2_v2',recommendation=chosen,feature_sets=preprocessing,fold_configuration=cfg,source_transformations='transformation_ledger.csv; original plus CT0009/CT0008 lagged ratio',penalty_policy=spec['penalty_policy']))
    ledger=pd.read_csv(out/'transformation_ledger.csv')
    if 'lag__agricultural_land_share' in X:
        ledger=pd.concat([ledger,pd.DataFrame([dict(feature_name='lag__agricultural_land_share',formula='100*CT0009/CT0008',source_variables='CT0009;CT0008',unit='%',time='t-1',purpose='land-use/endowment proxy; no full confounding claim')])],ignore_index=True)
    ledger['phase2_eligible']=ledger.feature_name.isin(X.columns);ledger.to_csv(out/'transformation_ledger.csv',index=False)
    newfreq=frequency[frequency.method.eq(chosen if chosen!='full' else 'elastic_net')].drop(columns='prespecified_moderator')
    table=reviewed.merge(newfreq,on='feature_name',how='left');table['recommended']=table.feature_name.isin(final_sets[chosen])
    for method in ['lasso','elastic_net']:
        for task in ['outcome','treatment']:
            table[f'selected_by_{method}_{task}']=table.feature_name.isin(final_details[method][task]['selected'])
    table['statistical_reasoning']=table.apply(lambda r:f"Outcome frequency {r.outcome_frequency:.2f}; treatment {r.treatment_frequency:.2f}; pure union {r.pure_union_frequency:.2f}; forced economic/design/moderator={r.mandatory_economic_assumed}/{r.mandatory_design}/{r.prespecified_moderator}. Selection coefficients are nuisance associations, not causal effects.",axis=1)
    table.to_csv(out/'feature_selection_results.csv',index=False)
    unexplained=table[table.recommended & table.economic_reasoning_status.eq('UNEXPLAINED')].feature_name.tolist()
    interpretation=['# Phase 2 economic interpretation','Causal admissibility and protected core remain provisional. Codebook verifies definition; hypothesis is not a proven causal edge.','']
    for r in table.itertuples():
        interpretation.extend([f'## {r.feature_name}',f'Definition: {r.definition}. Source: {r.source_variable}. Unit: {r.unit}. Time: {r.measurement_time}.',f'Transformation: {r.transformation}. Role: {r.causal_role}.',f'Decision: {r.decision_reason}. Recommended={r.recommended}; eligible={r.phase2_eligible}.',f'Statistics: {r.statistical_reasoning}',f'Economic reasoning [{r.economic_reasoning_status}]: {r.economic_reasoning}',f'Evidence boundary: {r.mechanism_evidence}',''])
    interpretation += ['## Recommended UNEXPLAINED','; '.join(unexplained) or 'None.','## All remaining UNEXPLAINED','; '.join(table.loc[table.economic_reasoning_status.eq('UNEXPLAINED'),'feature_name'])]
    (out/'economic_interpretation.md').write_text('\n'.join(interpretation),encoding='utf-8')
    write_json(out/'unexplained_features.json',dict(recommended=unexplained,all_candidates=table.loc[table.economic_reasoning_status.eq('UNEXPLAINED'),'feature_name'].tolist(),quarantined=table.loc[~table.phase2_eligible,'feature_name'].tolist()))
    # Fair old/new loss comparison: apply BOTH sets' stored OOF slopes to Phase 2 reference residuals.
    old=pd.read_csv(root/'outputs/regularization_feature_engineering/oof_predictions.csv');new=pd.read_csv(out/'primary/oof_predictions.csv')
    ref=new[new.feature_set.eq('full')][['seed','province_id','treatment_year','reference_outcome_residual','reference_treatment_residual']]
    common=[]
    for phase,pred in [('Phase 1',old),('Phase 2',new)]:
        data=pred.drop(columns=['reference_outcome_residual','reference_treatment_residual']).merge(ref,on=['seed','province_id','treatment_year'],validate='many_to_one')
        for model,col in [('DML','dml_training_slope'),('CF','cf_partial_slope')]:
            data['common_r_loss']=(data.reference_outcome_residual-data[col]*data.reference_treatment_residual)**2
            result=data.groupby('feature_set').common_r_loss.mean().reset_index();result['phase']=phase;result['model']=model;common.append(result)
    pd.concat(common).to_csv(out/'phase1_phase2_common_reference_comparison.csv',index=False)
    frozen={'candidate_features':list(X),'feature_sets':final_sets,'recommendation':chosen,'unexplained':unexplained,'specification':spec}
    write_json(out/'frozen_handoff.json',frozen)
    from dag import draw
    draw(out/'dag',True,sum(not c.startswith(('region_','treatment_year_')) and c!='lag__state_investment_share' for c in final_sets[chosen]))
    from report import build_report
    build_report(root,here,out,A,reviewed,primary,allresults,paired,final_sets,chosen,spec,unexplained)
