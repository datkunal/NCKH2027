"""Deterministic transformations on copied inputs; no learned full-sample filtering."""
from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd

GROUPS = {
    'Population and urbanization': ['area_total','population','population_urban','population_density','sex_ratio','birth_rate','death_rate','tfr','infant_mortality','in_migration_rate','out_migration_rate','life_expectancy','literacy_rate','urbanization_rate'],
    'Labor and employment': ['labor_force','employed','employed_agri','employed_ind','employed_serv','trained_labor_rate','unemployment_rate','underemployment_rate','labor_productivity'],
    'Historical economic performance': ['grdp_current','grdp_real','grdp_growth_index','grdp_pc','grdp_real_pc','grdp_deflator','grdp_real_growth'],
    'Economic structure': ['grdp_current_agri','grdp_current_ind','grdp_current_serv','grdp_current_tax','grdp_real_agri','grdp_real_ind','grdp_real_serv','fishery_output','timber_output','industrial_production_index'],
    'Fiscal capacity': ['budget_rev_domestic','budget_exp_dev_invest','budget_rev_domestic_to_grdp','budget_exp_dev_invest_to_grdp'],
    'Investment and capital': ['invest_total','invest_state','invest_nonstate','invest_to_grdp','state_investment_share'],
    'Foreign direct investment': ['invest_fdi','invest_fdi_to_grdp','fdi_projects','fdi_registered_usd'],
    'Enterprise development': ['firms_new','firms_active','firm_workers','firm_capital','firm_avg_income','firm_profit','coops','household_biz','household_biz_workers','retail_goods','retail_accom_food'],
    'Infrastructure': ['passengers','freight','housing_floor_area','fixed_phone_subs','mobile_subs','internet_subs','internet_per_100'],
    'Human capital and social conditions': ['preschool_students','schools','classes','teachers','students','hospitals','hospital_beds','doctors','doctors_per_10k','beds_per_10k','vaccination_rate','income_per_capita_month','poverty_rate','students_per_teacher','social_ins_members','health_ins_members','unemp_ins_members']
}
GROUP_OF = {v:g for g,vs in GROUPS.items() for v in vs}
# Explicit transformations, chosen by variable definition before seeing evaluation outcomes.
LOG_LEVELS = set('area_total population population_urban population_density labor_force employed employed_agri employed_ind employed_serv grdp_current grdp_current_agri grdp_current_ind grdp_current_serv grdp_current_tax grdp_real grdp_real_agri grdp_real_ind grdp_real_serv budget_rev_domestic budget_exp_dev_invest social_ins_members health_ins_members unemp_ins_members invest_total invest_state invest_nonstate invest_fdi fdi_projects firms_new firms_active firm_workers firm_capital firm_avg_income coops household_biz household_biz_workers retail_goods retail_accom_food passengers freight housing_floor_area fishery_output timber_output fixed_phone_subs mobile_subs internet_subs preschool_students schools classes teachers students hospitals hospital_beds doctors income_per_capita_month grdp_pc grdp_real_pc labor_productivity'.split())
SIGNED_LOG = {'firm_profit', 'fdi_registered_usd'}
RATIO_SPECS = {
    'share_grdp_agri': ('grdp_current_agri','grdp_current'),
    'share_grdp_ind': ('grdp_current_ind','grdp_current'),
    'share_grdp_serv': ('grdp_current_serv','grdp_current'),
    'share_employed_agri': ('employed_agri','employed'),
    'share_employed_ind': ('employed_ind','employed'),
    'state_investment_share': ('invest_state','invest_total')
}
DERIVED = {
    'grdp_pc':('grdp_current/population','Triệu đồng/người'),
    'grdp_real_pc':('grdp_real/population','Triệu đồng/người; giá 2010'),
    'labor_productivity':('grdp_real/employed','Triệu đồng/người; giá 2010'),
    'grdp_deflator':('100*grdp_current/grdp_real','2010=100'),
    'urbanization_rate':('100*population_urban/population','%'),
    'invest_to_grdp':('100*invest_total/grdp_current','%'),
    'invest_fdi_to_grdp':('100*invest_fdi/grdp_current','%'),
    'budget_rev_domestic_to_grdp':('100*budget_rev_domestic/grdp_current','%'),
    'budget_exp_dev_invest_to_grdp':('100*budget_exp_dev_invest/grdp_current','%'),
    'internet_per_100':('100*internet_subs/population','Thuê bao/100 dân'),
    'students_per_teacher':('1000*students/teachers','Học sinh/giáo viên'),
    'grdp_real_growth':('100*(grdp_real_t/grdp_real_t_minus_1-1)','%')
}

def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=lambda o:o.item() if isinstance(o,np.generic) else str(o)), encoding='utf-8')

def temporal_align(panel):
    """Join exact calendar years; never positional shift over a gap."""
    assert not panel.duplicated(['province_id','year']).any()
    base = panel[['province_id','province_name','region','year','invest_state','invest_total','grdp_real']].copy()
    base = base.rename(columns={'year':'treatment_year','grdp_real':'grdp_real_t'})
    base['treatment'] = 100*base.invest_state/base.invest_total.where(base.invest_total>0)
    future = panel[['province_id','year','grdp_growth_index','grdp_real','has_preliminary']].rename(columns={'year':'outcome_year','grdp_real':'grdp_real_next','has_preliminary':'outcome_preliminary'})
    future['treatment_year'] = future.outcome_year-1
    aligned = base.merge(future,on=['province_id','treatment_year'],how='left',validate='one_to_one')
    aligned['outcome'] = aligned.grdp_growth_index-100
    aligned['outcome_from_levels'] = 100*(aligned.grdp_real_next/aligned.grdp_real_t-1)
    lag = panel.copy().rename(columns={'year':'covariate_year'})
    lag['treatment_year'] = lag.covariate_year+1
    lag = lag.drop(columns=['province_name','region']).rename(columns={c:f'rawlag__{c}' for c in panel.columns if c not in ['province_id','province_name','region','year']})
    return aligned.merge(lag,on=['province_id','treatment_year'],how='left',validate='one_to_one')

def prepare(root, out):
    inp = root/'data/input'
    panel = pd.read_csv(inp/'panel_clean.csv')
    cat = pd.read_csv(inp/'indicators.csv').fillna('')
    obs = pd.read_csv(inp/'observations_clean.csv')
    meta = {r['panel_var']:r for r in cat.to_dict('records') if r['panel_var']}
    rows = temporal_align(panel)
    rows['exclusion_reason'] = ''
    rows.loc[rows.outcome_year.isna(),'exclusion_reason'] = 'no_exact_t_plus_1_outcome'
    rows.loc[rows.covariate_year.isna(),'exclusion_reason'] += ';no_exact_t_minus_1_covariates'
    rows.loc[~np.isfinite(rows.treatment)|~rows.treatment.between(0,100),'exclusion_reason'] += ';invalid_treatment'
    rows.loc[rows.outcome.isna(),'exclusion_reason'] += ';missing_outcome'
    rows[['province_id','treatment_year','outcome_year','covariate_year','exclusion_reason']].to_csv(out/'alignment_audit.csv',index=False)
    aligned = rows.loc[rows.exclusion_reason.eq('')].copy().reset_index(drop=True)
    assert (aligned.outcome_year==aligned.treatment_year+1).all()
    assert (aligned.covariate_year==aligned.treatment_year-1).all()
    raw_exclude = {'province_id','province_name','region','year','post2020','covid','has_preliminary','has_break','break_vars','corrected_vars'}
    numeric = [c for c in panel if c not in raw_exclude]
    X, dictionary, ledger = pd.DataFrame(index=aligned.index), [], []
    for c in numeric:
        raw = aligned[f'rawlag__{c}'].astype(float)
        unit = meta.get(c,{}).get('unit',DERIVED.get(c,('', ''))[1])
        formula = DERIVED.get(c,('identity',''))[0]
        transformation = 'identity'
        if c in LOG_LEVELS:
            transformed = np.log1p(raw.where(raw>=0))
            name = f'lag__log1p_{c}'
            transformation = 'log1p(value_in_original_units); negative values -> NA'
        elif c in SIGNED_LOG:
            transformed = np.sign(raw)*np.log1p(raw.abs())
            name = f'lag__signedlog_{c}'
            transformation = 'sign(value)*log1p(abs(value))'
        else:
            transformed, name = raw, f'lag__{c}'
        X[name] = transformed
        desc = meta.get(c,{}).get('path_vi', c) if c in meta else formula
        group = GROUP_OF[c]
        quality = obs.loc[obs.indicator_id.eq(meta.get(c,{}).get('indicator_id',''))]
        info = dict(feature_name=name,original_feature=c,definition=desc,source_variable=c,unit=unit,
                    measurement_time='t-1',economic_group=group,transformation=transformation,
                    source_formula=formula,causal_role='candidate confounder/prognostic; unconfirmed',
                    causal_validity_status='TEMPORALLY_ELIGIBLE_ASSUMPTION_REVIEW',
                    data_quality_status=f'missing_lag={raw.isna().mean():.3f}; retrospectively_revised_vintage; source_breaks={int(quality.series_break.sum())}',
                    dag_node=group,evidence_source='copied indicators.csv; original 01_build_base.py',mandatory_control=False)
        dictionary.append(info)
        ledger.append(dict(feature_name=name,formula=transformation,source_variables=c,source_formula=formula,unit=unit,time='t-1',purpose='compress scale while retain economic meaning' if c in LOG_LEVELS|SIGNED_LOG else 'pre-treatment contextual predictor'))
    for c,(num,den) in RATIO_SPECS.items():
        name = f'lag__{c}'
        X[name] = 100*aligned[f'rawlag__{num}']/aligned[f'rawlag__{den}'].where(aligned[f'rawlag__{den}']>0)
        group = 'Economic structure' if c.startswith('share_grdp') else ('Labor and employment' if c.startswith('share_employed') else 'Investment and capital')
        dictionary.append(dict(feature_name=name,original_feature=f'{num};{den}',definition=c,source_variable=f'{num};{den}',unit='%',measurement_time='t-1',economic_group=group,transformation=f'100*{num}/{den}; denominator>0',source_formula=f'100*{num}/{den}',causal_role='candidate confounder/prognostic; unconfirmed',causal_validity_status='TEMPORALLY_ELIGIBLE_ASSUMPTION_REVIEW',data_quality_status='retrospectively_revised_vintage; inherits source quality',dag_node=group,evidence_source='copied indicators.csv; proposed ratio adaptation',mandatory_control=False))
        ledger.append(dict(feature_name=name,formula=f'100*{num}/{den}',source_variables=f'{num};{den}',source_formula='ratio',unit='%',time='t-1',purpose='scale-free composition/history control'))
    X = X.copy()
    mandatory = []
    for r in ['MRD','NCC','NMM','RRD','SE']:
        name = f'region_{r}'
        X[name] = (aligned.region==r).astype(float)
        mandatory.append(name)
    for y in range(2017,2024):
        name = f'treatment_year_{y}'
        X[name] = (aligned.treatment_year==y).astype(float)
        mandatory.append(name)
    for name in mandatory:
        dictionary.append(dict(feature_name=name,original_feature='region' if name.startswith('region') else 'year',definition=name,source_variable='region' if name.startswith('region') else 'year',unit='0/1',measurement_time='time-invariant' if name.startswith('region') else 'calendar t; known ex ante',economic_group='Design controls',transformation='predefined dummy; CH/2016 reference',source_formula='indicator',causal_role='design control, not confirmed economic confounder',causal_validity_status='DESIGN_CONTROL',data_quality_status='complete',dag_node='Region and calendar',evidence_source='prespecified engineering design',mandatory_control=True))
    X = X.replace([np.inf,-np.inf],np.nan)
    moderators = ['lag__urbanization_rate','lag__log1p_grdp_real_pc','lag__trained_labor_rate','lag__invest_to_grdp','lag__share_grdp_ind']
    pd.DataFrame(dictionary).to_csv(out/'data_dictionary.csv',index=False)
    pd.DataFrame(ledger).to_csv(out/'transformation_ledger.csv',index=False)
    aligned.to_csv(out/'aligned_dataset_audit.csv',index=False)
    X.to_csv(out/'candidate_features_unimputed.csv',index=False)
    profile = pd.DataFrame({'variable':numeric,'missing_fraction':[panel[c].isna().mean() for c in numeric], 'unique':[panel[c].nunique() for c in numeric], 'near_constant_fraction':[panel[c].value_counts(normalize=True).max() for c in numeric]})
    profile.to_csv(out/'raw_variable_profile.csv',index=False)
    accounting=[]
    for label,parts,total in [
        ('investment', ['invest_state','invest_nonstate','invest_fdi'],'invest_total'),
        ('grdp_current', ['grdp_current_agri','grdp_current_ind','grdp_current_serv','grdp_current_tax'],'grdp_current'),
        ('grdp_real', ['grdp_real_agri','grdp_real_ind','grdp_real_serv'],'grdp_real'),
        ('employment', ['employed_agri','employed_ind','employed_serv'],'employed')]:
        components=panel[parts].sum(axis=1,min_count=len(parts))
        discrepancy=(components-panel[total])/panel[total].where(panel[total]>0)*100
        for i in panel.index:
            accounting.append(dict(province_id=panel.province_id[i],year=int(panel.year[i]),identity=label,relative_discrepancy_pct=discrepancy[i],all_parts_observed=bool(panel.loc[i,parts].notna().all()),note='Descriptive audit only; missing tax can reflect source conventions; real GRDP may include net taxes'))
    pd.DataFrame(accounting).to_csv(out/'accounting_identities_audit.csv',index=False)
    obs.groupby('indicator_id').agg(rows=('value','size'),nonmissing=('value','count'),preliminary=('is_preliminary','sum'),breaks=('series_break','sum')).reset_index().to_csv(out/'long_indicator_profile.csv',index=False)
    pd.DataFrame([dict(variable=c,role='identifier' if c in ['province_id','province_name'] else ('design context' if c in ['region','year'] else ('audit-only quality flag' if c in raw_exclude else 'economic candidate only at lag t-1')),same_year_eligibility='excluded as contemporaneous economic control' if c not in raw_exclude else 'metadata/audit only',reason='predetermined temporal design; causal review still required') for c in panel]).to_csv(out/'raw_causal_roles_audit.csv',index=False)
    corr = X.corr()
    pairs = [(a,b,float(corr.loc[a,b])) for i,a in enumerate(X) for b in X.columns[i+1:] if abs(corr.loc[a,b])>=.95]
    pd.DataFrame(pairs,columns=['feature_a','feature_b','correlation']).to_csv(out/'high_correlations_audit.csv',index=False)
    years = sorted(panel.year.unique().tolist())
    audit = dict(raw_rows=len(panel),raw_columns=len(panel.columns),provinces=panel.province_id.nunique(),years=years,balanced=bool(panel.groupby('province_id').year.nunique().eq(len(years)).all()),duplicates=int(panel.duplicated(['province_id','year']).sum()),long_rows=len(obs),long_duplicates=int(obs.duplicated(['indicator_id','province_id','year']).sum()),aligned_rows=len(aligned),treatment_years=sorted(aligned.treatment_year.unique().tolist()),outcome_years=sorted(aligned.outcome_year.unique().tolist()),candidate_features=len(X.columns),design_controls=mandatory,confirmed_mandatory_economic_confounders=[],mandatory_review='No confirmed mandatory economic confounders; region/year are design controls only',high_correlation_pairs=len(pairs),outcome_definition='CT0064 official real-GRDP development index(t+1) minus 100; NOT level-ratio by default',treatment_definition='100*CT0376/CT0375 at t; proposal aligned but precise composition/intervention requires confirmation',outcome_disagreement_gt_5pp=int(((aligned.outcome-aligned.outcome_from_levels).abs()>5).sum()),outcome_max_disagreement=float((aligned.outcome-aligned.outcome_from_levels).abs().max()),preliminary_outcomes=int(aligned.outcome_preliminary.sum()),series_break_observations=int(obs.series_break.sum()),preliminary_observations=int(obs.is_preliminary.sum()),scope='all 87 existing panel economic variables + six ratios + calendar/region; not all 1458 long-form indicators',exclusion_reasons=rows.loc[rows.exclusion_reason.ne(''),'exclusion_reason'].value_counts().to_dict())
    write_json(out/'data_audit.json',audit)
    return aligned,X,pd.DataFrame(dictionary),mandatory,moderators,audit
