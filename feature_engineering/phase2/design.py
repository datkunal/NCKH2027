"""Phase 2 economic review specified before new numerical evaluation."""
import json
import hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from delivery import ECONOMIC_HYPOTHESES,RATIO_REASON

CORE=['lag__log1p_grdp_real_pc','lag__grdp_growth_index','lag__log1p_population','lag__urbanization_rate','lag__trained_labor_rate','lag__budget_rev_domestic_to_grdp','lag__invest_to_grdp','lag__state_investment_share','lag__share_grdp_agri','lag__share_grdp_ind']
QUARANTINE={
 'lag__sex_ratio':'No defensible D/Y mechanism established; demographic proxy may encode omitted composition.',
 'lag__birth_rate':'No specific one-year investment-allocation/growth mechanism established.',
 'lag__death_rate':'Health/shock proxy without resolved adjustment role.',
 'lag__tfr':'Long demographic horizon; short-run adjustment role unresolved.',
 'lag__infant_mortality':'Potential health/service proxy; role not established.',
 'lag__life_expectancy':'Slow health proxy with incomplete measurement; short-run role unresolved.',
 'lag__vaccination_rate':'Child health service coverage is not contemporaneous productive human capital; role unresolved.',
 'lag__log1p_fixed_phone_subs':'Legacy technology proxy strongly dependent on adoption/time; allocation role unresolved.',
 'lag__grdp_real_growth':'Growth from levels has verified numerical discrepancies; use official historical growth index instead.',
 'lag__log1p_grdp_current_tax':'Known source convention changes for net taxes in original correction log; comparability unresolved.'}
REVIEW14={
 'out_migration_rate':('Proxy/prognostic','Xuất cư là số người rời tỉnh tương đối dân số (‰), không phải net migration. Có thể phản ánh điều kiện việc làm nền và làm thay đổi nguồn lao động; liên hệ với phân bổ đầu tư chỉ là giả thuyết, chưa xác nhận.', 'PLAUSIBLE'),
 'literacy_rate':('Human-capital proxy/prognostic','Tỷ lệ biết chữ của dân số từ 15 tuổi trở lên phản ánh nền kỹ năng cơ bản, khác tỷ lệ lao động qua đào tạo. Có thể liên quan năng lực hấp thụ vốn; không khẳng định quyết định allocation vốn Nhà nước.', 'PLAUSIBLE'),
 'fdi_projects':('Investment-demand proxy','Số dự án FDI được cấp phép đo dòng dự án được chấp thuận, không phải tổng vốn FDI thực hiện. Có thể phản ánh nhu cầu hạ tầng và triển vọng năng lực sản xuất; lag tránh dùng phản ứng cùng năm với treatment.', 'PLAUSIBLE'),
 'firm_profit':('Business-cycle proxy/prognostic','Tổng lợi nhuận trước thuế của doanh nghiệp đang hoạt động có kết quả sản xuất kinh doanh, đơn vị tỷ đồng; có thể âm. Signed-log giữ lỗ, phản ánh điều kiện kinh doanh và khả năng tự tài trợ quá khứ; không coi đây là lợi nhuận sau thuế hay causal confounder đã xác nhận.', 'PLAUSIBLE'),
 'industrial_production_index':('Historical prognostic/structure proxy','Chỉ số sản xuất công nghiệp (%) đo diễn biến sản xuất công nghiệp, không phải tỷ trọng công nghiệp trong GRDP. Có thể dự báo chu kỳ tăng trưởng tổng thể; vai trò allocation đầu tư cần review.', 'PLAUSIBLE'),
 'freight':('Infrastructure/activity proxy','Khối lượng hàng hóa vận chuyển của vận tải địa phương (nghìn tấn), không phải tấn-km hay năng lực đường. Có thể phản ánh hoạt động kinh tế và cầu kết nối; log1p nén quy mô, không biến biến này thành đo lường hạ tầng trực tiếp.', 'PLAUSIBLE'),
 'housing_floor_area':('Construction-cycle proxy','Diện tích sàn xây dựng nhà ở hoàn thành trong năm (nghìn m²), không phải tồn kho nhà ở hoặc diện tích/người. Lag phản ánh chu kỳ xây dựng và hoạt động liên quan; cơ chế allocation chỉ là giả thuyết.', 'PLAUSIBLE'),
 'grdp_deflator':('Price/composition proxy','100×GRDP giá hiện hành/GRDP giá so sánh 2010 là deflator hàm ý, không phải CPI. Có thể phản ánh biến động giá và cơ cấu sản xuất liên quan đầu tư danh nghĩa và tăng trưởng thực; giữ dưới dạng index, không diễn giải như tác động giá nhân quả.', 'PLAUSIBLE')}
REFERENCES={
 'WB2045':'https://www.worldbank.org/en/country/vietnam/publication/viet-nam-2045-breaking-through-institutions-for-a-high-income-future',
 'WB2035':'https://documents1.worldbank.org/curated/en/936571467996735625/pdf/103435-PUB-PUBLIC-VN2035-English-Final.pdf',
 'GSO_reporting':'https://congbao.chinhphu.vn/van-ban/thong-tu-so-20-2024-tt-bkhdt-43261/52907.htm'}

def review(aligned,X,dictionary,design_controls,moderators,root,out):
    inp=root/'data/input';obs=pd.read_csv(inp/'observations_clean.csv');cat=pd.read_csv(inp/'indicators.csv').fillna('')
    p=pd.read_csv(inp/'panel_clean.csv')
    # CT0009: catalog-screened agricultural land; same unit as total area.
    land=obs[obs.indicator_id.eq('CT0009')][['province_id','year','value']].copy()
    assert not land.duplicated(['province_id','year']).any()
    land['treatment_year']=land.year+1
    joined=aligned[['province_id','treatment_year','rawlag__area_total']].merge(land,on=['province_id','treatment_year'],how='left',validate='one_to_one')
    share=100*joined.value/joined.rawlag__area_total.where(joined.rawlag__area_total>0)
    add=bool(share.notna().all() and share.between(0,100).all() and cat.loc[cat.indicator_id.eq('CT0009'),'unit'].iloc[0]=='Nghìn ha')
    if add:
        X=X.copy();X['lag__agricultural_land_share']=share.to_numpy()
        d=dict(feature_name='lag__agricultural_land_share',original_feature='CT0009;area_total',definition='Tỷ trọng đất nông nghiệp trong tổng diện tích tự nhiên',source_variable='CT0009;CT0008',unit='%',measurement_time='t-1',economic_group='Economic structure',transformation='100*agricultural_land/area_total; same nghin-ha units',source_formula='100*CT0009/CT0008',causal_role='land-use/endowment proxy; unconfirmed confounder',causal_validity_status='TEMPORALLY_ELIGIBLE_ASSUMPTION_REVIEW',data_quality_status='complete in aligned sample; source break flags retained',dag_node='Economic structure',evidence_source='copied catalog CT0009/CT0008; observed values; analyst hypothesis',mandatory_control=False)
        dictionary=pd.concat([dictionary,pd.DataFrame([d])],ignore_index=True)
    profile=obs.groupby('indicator_id').agg(observed=('value','count'),rows=('value','size'),preliminary=('is_preliminary','sum'),series_breaks=('series_break','sum')).reset_index()
    catalog=cat.merge(profile,on='indicator_id',how='left')
    catalog['review_status']=np.where(catalog.panel_var.ne(''),'EXISTING_PANEL',np.where(catalog.indicator_id.eq('CT0009')&add,'ADDED_AFTER_SEMANTIC_QUALITY_REVIEW','CATALOG_SCREENED_NOT_ADDED'))
    catalog['decision_reason']=np.where(catalog.review_status.eq('CATALOG_SCREENED_NOT_ADDED'),'Not promoted without variable-level timing/role and hierarchy review; no automated causal eligibility claim','See feature-level dictionary and adjustment specification')
    catalog.to_csv(out/'long_catalog_review.csv',index=False)
    old=pd.read_csv(root/'outputs/regularization_feature_engineering/feature_selection_results.csv').set_index('feature_name')
    rows=[]
    for _,r in dictionary.iterrows():
        r=r.to_dict();name=r['feature_name'];source=r['original_feature']
        reason=RATIO_REASON.get(name,ECONOMIC_HYPOTHESES.get(source,''))
        status='PLAUSIBLE' if reason else 'UNEXPLAINED'
        role='candidate adjustment/prognostic; provisional'
        if source in REVIEW14:role,reason,status=REVIEW14[source]
        if name in CORE:role='ASSUMED_MANDATORY_ECONOMIC_CONFOUNDER; mentor approval pending'
        if name=='lag__state_investment_share':role+='; treatment history'
        if name in moderators:role+='; prespecified potential moderator'
        if name=='lag__agricultural_land_share':reason='Cơ cấu đất nền có thể liên quan nhu cầu hạ tầng nông nghiệp và mức tiếp xúc sản xuất nông nghiệp; đây là endowment proxy, chưa xác nhận sufficiency cho confounding.';status='PLAUSIBLE'
        if name in QUARANTINE:
            role='QUARANTINED; unresolved role or comparability'
            if source not in REVIEW14:reason='';status='UNEXPLAINED'
        if name in design_controls:role='MANDATORY_DESIGN_CONTROL';reason='';status='NOT_APPLICABLE'
        r.update(causal_role=role,economic_reasoning=reason,economic_reasoning_status=status,phase2_eligible=name not in QUARANTINE,decision_reason=QUARANTINE.get(name,'Retained as lagged candidate under stated assumptions; no causal sufficiency certification'),mandatory_economic_assumed=name in CORE,mandatory_design=name in design_controls,prespecified_moderator=name in moderators,prior_en_selected=bool(name in old.index and old.loc[name,'final_status']=='RECOMMENDED_PROVISIONAL'),mechanism_evidence='Codebook verifies meaning only; analyst hypothesis. WB2035/WB2045 support broad development context, not this causal edge.',causal_validity_status='QUARANTINED' if name in QUARANTINE else 'PROVISIONAL_ADMISSIBILITY_REQUIRES_REVIEW')
        rows.append(r)
    reviewed=pd.DataFrame(rows)
    reviewed.to_csv(out/'data_dictionary.csv',index=False)
    reviewed.to_csv(out/'economic_causal_review_all_candidates.csv',index=False)
    reviewed[reviewed.prior_en_selected & reviewed.original_feature.isin(['sex_ratio','birth_rate','death_rate','tfr','out_migration_rate','literacy_rate','fdi_projects','firm_profit','industrial_production_index','freight','housing_floor_area','fixed_phone_subs','vaccination_rate','grdp_deflator'])].to_csv(out/'review_14_unexplained.csv',index=False)
    spec=dict(mandatory_design_controls=design_controls,mandatory_economic_assumed=CORE,mandatory_economic_confirmed=[],mentor_status='REQUIRES HUMAN CONFIRMATION',penalty_policy='All columns including mandatory controls are penalized in Lasso/EN predictive regressions; protected columns forced back into both downstream feature sets. This is not unpenalized post-double-selection.',potential_moderators=moderators,quarantined=QUARANTINE,additional_indicator='CT0009 agricultural land share' if add else None,candidate_adjustment='Eligible lagged economic covariates, protected core and region/year; not proven sufficient',mediators_excluded='All post-treatment infrastructure/productivity responses at t/t+1',colliders='Selection into project approval/reporting could be a collider; not observed/conditioned on; roles of weak proxies remain uncertain',identification='Conditional exchangeability/consistency/overlap/no interference not verified',tradeoff=dict(status='PROVISIONAL; not mentor-approved or preregistered',relative_loss_tolerances=[.01,.02,.05],minimum_dimension_reduction=.30,primary_rule='Prefer most compact regularized procedure with mean relative R-loss increase <=2% in BOTH models and protected-core coverage; retain Full alternative; report conditional bootstrap uncertainty; no formal noninferiority',known_phase1_results=True))
    (out/'adjustment_specification.json').write_text(json.dumps(spec,ensure_ascii=False,indent=2))
    (out/'pre_evaluation_design_sha256.txt').write_text(hashlib.sha256(json.dumps(spec,sort_keys=True).encode()).hexdigest())
    return X[[c for c in X if c not in QUARANTINE]],reviewed,design_controls+CORE,spec

def audit(aligned,X,root,out):
    obs=pd.read_csv(root/'data/input/observations_clean.csv');cat=pd.read_csv(root/'data/input/indicators.csv').fillna('')
    relevant=obs[obs.indicator_id.isin(['CT0064','CT0054','CT0375','CT0376'])]
    details=[];flags=[]
    for i,r in aligned.iterrows():
        own=relevant[relevant.province_id.eq(r.province_id)]
        now=own[own.year.eq(r.treatment_year)];nxt=own[own.year.eq(r.outcome_year)]
        target=nxt[nxt.indicator_id.eq('CT0064')]
        brk=bool(now[now.indicator_id.isin(['CT0375','CT0376'])].series_break.any() or target.series_break.any())
        flags.append(brk)
        if abs(r.outcome-r.outcome_from_levels)>5:
            lev0=now[now.indicator_id.eq('CT0054')];lev1=nxt[nxt.indicator_id.eq('CT0054')]
            s0=';'.join(lev0.source.astype(str));s1=';'.join(lev1.source.astype(str))
            details.append(dict(province_id=r.province_id,province=r.province_name,treatment_year=int(r.treatment_year),outcome_year=int(r.outcome_year),official_growth=r.outcome,level_growth=r.outcome_from_levels,difference_pp=r.outcome-r.outcome_from_levels,absolute_difference_pp=abs(r.outcome-r.outcome_from_levels),source_t=s0,source_t_plus_1=s1,source_switch_observed=s0!=s1,level_series_break_flag=bool(lev1.series_break.any()),cause_status='Source switch/CSV flag observed where shown; cause/revision not independently verified in original publication',proposed_action='retain official outcome primary; exclude row in sensitivity; no invented correction'))
    aligned=aligned.copy();aligned['target_treatment_break_flag']=flags
    pd.DataFrame(details).to_csv(out/'growth_discrepancies_8.csv',index=False)
    aligned[aligned.outcome_preliminary.eq(1)][['province_id','province_name','treatment_year','outcome_year','outcome']].to_csv(out/'preliminary_outcomes_120.csv',index=False)
    for axis,groups in [('province',aligned.province_id),('year',aligned.treatment_year)]:
        X.isna().groupby(groups).mean().to_csv(out/f'missingness_by_{axis}.csv')
    pd.DataFrame([dict(feature=c,missing_fraction=X[c].isna().mean(),largest_value_fraction=X[c].value_counts(normalize=True).max(),near_constant=bool(X[c].value_counts(normalize=True).max()>=.95),n_unique=X[c].nunique()) for c in X]).to_csv(out/'near_constant_missingness.csv',index=False)
    corr=X.corr();parent={c:c for c in X}
    def find(a):
        while parent[a]!=a:a=parent[a]
        return a
    pairs=[]
    for i,a in enumerate(X):
        for b in X.columns[i+1:]:
            if abs(corr.loc[a,b])>=.95:parent[find(a)]=find(b);pairs.append(dict(a=a,b=b,correlation=corr.loc[a,b]))
    pd.DataFrame(pairs).to_csv(out/'high_correlation_pairs.csv',index=False)
    pd.DataFrame([dict(feature=c,correlated_component=find(c)) for c in X]).to_csv(out/'high_correlation_groups.csv',index=False)
    pd.DataFrame([dict(denominator=name,minimum=float(aligned[name].min()),nonpositive=int((aligned[name]<=0).sum()),missing=int(aligned[name].isna().sum())) for name in ['invest_total','rawlag__population','rawlag__grdp_current','rawlag__grdp_real','rawlag__employed','rawlag__teachers','rawlag__invest_total','rawlag__area_total']]).to_csv(out/'ratio_denominator_audit.csv',index=False)
    relevant.to_csv(out/'treatment_outcome_source_flags.csv',index=False)
    cat[cat.indicator_id.isin(['CT0375','CT0376','CT0064','CT0054'])].to_csv(out/'verified_indicator_definitions.csv',index=False)
    (out/'estimand_and_vintage.md').write_text('''# Treatment, outcome, estimand và vintage

CT0375 và CT0376 là tổng vốn và vốn khu vực Nhà nước thực hiện theo giá hiện hành,
cùng đơn vị tỷ đồng. D=100*CT0376/CT0375, mẫu số dương và tỷ trọng trong [0,100].
CT0064 là chỉ số phát triển GRDP tổng thể theo giá so sánh 2010 (%); Y=index−100.
Giữ định nghĩa Phase 1. Một điểm phần trăm tỷ trọng không là tăng 1% tương đối,
không xác định mức chi ngân sách; tử số tăng hoặc vốn khác giảm có thể cùng tăng D.
PLR là adjusted residual-variance-weighted slope; CF là conditional partial slope.
Causal interpretation cần exchangeability, intervention consistency, overlap và
no interference; chưa được mentor phê duyệt. Mandatory economic core là giả định
bảo vệ trước selection, không phải danh sách confounders đã xác minh.

Economic reference year kiểm tra được; publication vintage/release dates không có
trong CSV. Nguồn ghi ấn phẩm hồi tố, không chứng minh từng giá trị đã được công bố
tại t−1. Không bịa release dates; temporal validation vẫn là historical internal
sensitivity. Source switches/series-break flags không tự xác minh nguyên nhân sửa
GRDP. Dùng bảng growth_discrepancies_8.csv để review bản in với mentor.
''',encoding='utf-8')
    return aligned
