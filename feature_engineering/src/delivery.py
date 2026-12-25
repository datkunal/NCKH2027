"""Final refit handoff, evidence-bounded interpretation and evaluation summaries."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from data_pipeline import write_json
from modeling import jaccard_stability
from dag import finalize

# Analyst mechanism hypotheses, NOT assertions established for Vietnam.
ECONOMIC_HYPOTHESES = {
 'population':'Quy mô dân số có thể ảnh hưởng nhu cầu phân bổ vốn công; đồng thời đại diện quy mô thị trường và nguồn lao động cho tăng trưởng sau đó.',
 'population_urban':'Quy mô dân cư đô thị có thể tác động nhu cầu hạ tầng Nhà nước và mức tập trung hoạt động sản xuất, dịch vụ.',
 'population_density':'Mật độ dân số có thể liên quan chi phí cung ứng hạ tầng và ưu tiên đầu tư công; mật độ cũng phản ánh điều kiện tập trung kinh tế.',
 'area_total':'Diện tích tự nhiên có thể làm thay đổi chi phí kết nối giao thông và phân bố vốn công; đây chỉ là proxy địa lý, không thay thế chất lượng hạ tầng.',
 'urbanization_rate':'Tỷ lệ đô thị hóa thể hiện cơ cấu cư trú; nhu cầu hạ tầng đô thị có thể ảnh hưởng phân bổ vốn, còn agglomeration có thể làm hiệu quả vốn khác nhau.',
 'grdp_real_pc':'GRDP thực/người phản ánh mức phát triển nền; phân bổ vốn có thể theo nhu cầu bắt kịp hoặc năng lực hấp thụ, nên không áp đặt dấu tác động.',
 'grdp_pc':'GRDP danh nghĩa/người thể hiện mức thu nhập và quy mô giá địa phương; có thể liên quan ưu tiên phân bổ vốn và tăng trưởng, nhưng chịu ảnh hưởng mặt bằng giá.',
 'grdp_real':'Quy mô sản lượng thực quá khứ có thể liên quan khả năng huy động/tiếp nhận vốn và quán tính hoạt động sản xuất.',
 'grdp_current':'Quy mô sản lượng danh nghĩa có thể liên quan nền thu ngân sách và dự án đầu tư; cần phân biệt quy mô giá với tăng trưởng thực.',
 'grdp_growth_index':'Tăng trưởng thực quá khứ có thể ảnh hưởng phản ứng phân bổ đầu tư và kỳ vọng tăng trưởng; có thể tồn tại mean reversion nhưng chưa kiểm chứng.',
 'grdp_real_growth':'Tăng trưởng tính từ mức GRDP có thể phản ánh động lực quá khứ nhưng bị ảnh hưởng series breaks; chỉ là biến nền, cần review so với chỉ số chính thức.',
 'labor_productivity':'Năng suất lao động nền có thể liên quan khả năng hấp thụ vốn và lợi ích tăng trưởng của đầu tư; không diễn giải hệ số nuisance thành causal effect.',
 'labor_force':'Lực lượng lao động có thể ảnh hưởng địa điểm phân bổ dự án và năng lực mở rộng sản xuất ở năm sau.',
 'employed':'Quy mô việc làm phản ánh hoạt động kinh tế nền, có thể liên quan nhu cầu hạ tầng và năng lực tạo thêm sản lượng.',
 'trained_labor_rate':'Tỷ lệ lao động qua đào tạo đại diện kỹ năng nền; có thể ảnh hưởng thu hút dự án và năng lực sử dụng hạ tầng, nên là potential moderator.',
 'unemployment_rate':'Thất nghiệp nền có thể dẫn đến phân bổ đầu tư hỗ trợ hoạt động kinh tế và đồng thời dự báo phục hồi hoặc suy giảm tiếp diễn.',
 'budget_rev_domestic':'Thu nội địa quá khứ có thể đại diện năng lực tài khóa cho đầu tư; năng lực này cũng đi cùng nền hoạt động kinh tế và dịch vụ công.',
 'budget_exp_dev_invest':'Chi đầu tư phát triển ngân sách khác với toàn bộ vốn khu vực Nhà nước; giá trị quá khứ có thể phản ánh cam kết dự án và tác động kéo dài.',
 'budget_rev_domestic_to_grdp':'Thu nội địa/GRDP đo cường độ nguồn thu tương đối; có thể ảnh hưởng năng lực tài trợ dự án và chất lượng cung ứng công.',
 'budget_exp_dev_invest_to_grdp':'Chi đầu tư phát triển/GRDP đo cường độ chi ngân sách quá khứ; có thể phản ánh dự án đang triển khai và carryover sang tăng trưởng.',
 'invest_total':'Tổng vốn thực hiện quá khứ phản ánh chu kỳ tích lũy vốn; có thể liên quan cơ cấu phân bổ vốn năm hiện tại và tăng trưởng sau đó.',
 'invest_state':'Vốn khu vực Nhà nước trước treatment phản ánh lịch sử đầu tư và dự án nhiều năm; kiểm soát lịch sử làm estimand trở thành tác động năm hiện tại có điều kiện.',
 'invest_nonstate':'Vốn ngoài Nhà nước quá khứ có thể phản ánh hoạt động tư nhân; phân bổ vốn công có thể bổ sung hoặc thay thế vốn này, chưa áp đặt cơ chế hay dấu.',
 'invest_fdi':'Vốn FDI thực hiện trước treatment có thể liên quan nhu cầu hạ tầng công và năng lực sản xuất tương lai của địa phương.',
 'invest_to_grdp':'Đầu tư/GRDP quá khứ phản ánh cường độ tích lũy vốn; tác động biên của thay đổi cơ cấu đầu tư có thể phụ thuộc cường độ nền.',
 'invest_fdi_to_grdp':'FDI thực hiện/GRDP biểu thị cường độ vốn FDI nền, có thể liên quan cầu hạ tầng và mức tiếp xúc chuỗi sản xuất quốc tế.',
 'firms_active':'Số doanh nghiệp hoạt động phản ánh nền sản xuất chính thức; nhu cầu hạ tầng và tiềm năng tăng trưởng có thể cùng phụ thuộc nền doanh nghiệp này.',
 'firms_new':'Số doanh nghiệp mới quá khứ phản ánh động lực gia nhập; có thể liên quan ưu tiên đầu tư và nguồn tăng trưởng sau đó.',
 'internet_per_100':'Mật độ thuê bao internet đại diện một phần hạ tầng số; có thể liên quan nhu cầu nâng cấp mạng và điều kiện khai thác vốn, nhưng không đo chất lượng kết nối.',
 'students_per_teacher':'Số học sinh/giáo viên phản ánh tải hệ thống giáo dục; có thể liên quan ưu tiên chi và điều kiện nhân lực dài hạn, liên hệ với tăng trưởng một năm còn yếu.',
 'poverty_rate':'Tỷ lệ nghèo có thể liên quan phân bổ vốn hỗ trợ địa phương và ràng buộc nguồn lực tăng trưởng; thiếu dữ liệu theo năm cần xem xét nghiêm túc.',
 'income_per_capita_month':'Thu nhập dân cư quá khứ phản ánh điều kiện sống và cầu nội địa, có thể liên quan ưu tiên đầu tư và tăng trưởng; đây không phải GRDP/người.'
}
RATIO_REASON = {
 'lag__state_investment_share':'Tỷ trọng Nhà nước năm t−1 đo lịch sử treatment; có thể dự báo tính bền vững cơ cấu vốn và tác động kéo dài của dự án cũ. Điều kiện hóa lịch sử cần được xác nhận với estimand.',
 'lag__share_grdp_agri':'Tỷ trọng nông nghiệp quá khứ phản ánh cơ cấu sản xuất và mức tiếp xúc thời tiết; nhu cầu đầu tư công và triển vọng tăng trưởng có thể khác theo cơ cấu này.',
 'lag__share_grdp_ind':'Tỷ trọng công nghiệp quá khứ phản ánh nền sản xuất phụ thuộc hạ tầng và các dự án lớn; là potential moderator có cơ chế hợp lý nhưng chưa xác minh.',
 'lag__share_grdp_serv':'Tỷ trọng dịch vụ quá khứ phản ánh cơ cấu hoạt động và cầu hạ tầng đô thị; có thể liên quan cả phân bổ vốn và triển vọng tăng trưởng.',
 'lag__share_employed_agri':'Tỷ trọng lao động nông nghiệp phản ánh khả năng chuyển dịch lao động; có thể liên quan nhu cầu kết nối và nguồn tăng trưởng từ tái phân bổ.',
 'lag__share_employed_ind':'Tỷ trọng lao động công nghiệp phản ánh chuyên môn hóa sản xuất và nhu cầu hạ tầng; đây là covariate toàn tỉnh, không tạo mô hình theo ngành.'
}

def deliver(root,out,aligned,X,dictionary,mandatory,moderators,audit,cfg,details,folds,preprocessing,final_sets,final_details,dml,cf):
    recommended=final_sets['elastic_net']
    selected_rows=[]
    for _,row in dictionary.iterrows():
        r=row.to_dict();name=r['feature_name']
        for method in ['lasso','elastic_net']:
            for task in ['outcome','treatment']:
                r[f'selected_by_{method}_{task}']=name in final_details[method][task]['selected']
                r[f'{method}_{task}_frequency']=float(np.mean([name in a['details'][method][task]['selected'] for a in details]))
        r['selection_frequency']=float(np.mean([name in set(a['details']['elastic_net']['outcome']['selected'])|set(a['details']['elastic_net']['treatment']['selected']) for a in details]))
        r['retention_frequency_including_forced_controls']=float(np.mean([name in a['sets']['elastic_net'] for a in details]))
        r['potential_moderator']=name in moderators
        r['final_status']='RECOMMENDED_PROVISIONAL' if name in recommended else ('LASSO_ONLY' if name in final_sets['lasso'] else 'NOT_RETAINED_IN_FINAL_REFIT')
        reason=RATIO_REASON.get(name,ECONOMIC_HYPOTHESES.get(r['original_feature'],''))
        status='PLAUSIBLE' if reason else 'UNEXPLAINED'
        if name in mandatory:reason='';status='NOT_APPLICABLE'
        r['economic_reasoning']=reason
        r['economic_reasoning_status']=status
        r['statistical_reasoning']=(f"EN union in {r['selection_frequency']:.0%} of outer-training fits; final Lasso outcome/treatment={r['selected_by_lasso_outcome']}/{r['selected_by_lasso_treatment']}; final EN outcome/treatment={r['selected_by_elastic_net_outcome']}/{r['selected_by_elastic_net_treatment']}.")
        if name in mandatory:r['statistical_reasoning']+=' Retained by prespecified design, irrespective of coefficients.'
        if name in moderators:r['statistical_reasoning']+=' Prespecified potential moderator retained separately from prediction selection.'
        r['notes']='Mechanisms are analyst hypotheses; source dictionary supports definition only. Roles and sufficiency not causally verified. Coefficients are nuisance predictions.'
        if status=='UNEXPLAINED':r['notes']+=' Economic explanation blank; needs domain review.'
        selected_rows.append(r)
    selections=pd.DataFrame(selected_rows)
    selections.to_csv(out/'feature_selection_results.csv',index=False)
    all_features=list(X.columns)
    adjustment=[c for c in recommended if c in set(final_details['elastic_net']['outcome']['selected'])|set(final_details['elastic_net']['treatment']['selected'])|set(mandatory)]
    final_preprocessing={m:{t:final_details[m][t]['preprocessing'] for t in ['outcome','treatment']} for m in ['lasso','elastic_net']}
    selected=dict(candidate_features=all_features,mandatory_controls=mandatory,confirmed_mandatory_economic_confounders=[],mandatory_confounders_status='UNCONFIRMED; substantive review required',lasso_selected_features=final_sets['lasso'],elastic_net_selected_features=final_sets['elastic_net'],outcome_nuisance_features={m:final_details[m]['outcome']['selected'] for m in final_details},treatment_nuisance_features={m:final_details[m]['treatment']['selected'] for m in final_details},potential_moderators=moderators,recommended_adjustment_covariates=adjustment,recommended_causal_forest_inputs=recommended,excluded_features=[c for c in all_features if c not in recommended],excluded_raw_columns=['province identifiers as predictors','all contemporaneous economic variables at t','all future economic variables at t+1','quality flags','post2020/covid dummies redundant with calendar indicators'],features_requiring_economic_review=selections.loc[selections.economic_reasoning_status.eq('UNEXPLAINED'),'feature_name'].tolist(),features_requiring_causal_review=[c for c in all_features if c not in mandatory],recommendation_rule=cfg['recommendation_rule'],recommendation_status='provisional; predefined EN rationale, not effect size/p-value or heldout winner selection',fold_selections=folds,outer_hyperparameters=[dict(seed=a['seed'],fold=a['fold'],method=m,task=t,**a['details'][m][t]['hyperparameters']) for a in details for m in final_details for t in ['outcome','treatment']],final_hyperparameters={m:{t:final_details[m][t]['hyperparameters'] for t in ['outcome','treatment']} for m in final_details},fold_preprocessing=preprocessing,final_selection_preprocessing=final_preprocessing,evaluation_warning='Final full-sample set is a handoff refit, not the fixed feature set used on each heldout fold. Evaluation assesses the fold-adaptive selection procedure.')
    write_json(out/'selected_features.json',selected)
    final_coefs=[]
    for method in final_details:
        for task,info in final_details[method].items():
            for feature,b in info['coefficients'].items():
                final_coefs.append(dict(method=method,task=task,feature_name=feature,coefficient_standardized=b,coefficient_input_units=info['coefficients_input_units'][feature],selected=feature in info['selected'],refit_scope='full sample; handoff only'))
    pd.DataFrame(final_coefs).to_csv(out/'final_refit_coefficients.csv',index=False)
    pd.DataFrame([dict(method=m,task=t,**final_details[m][t]['hyperparameters']) for m in final_details for t in ['outcome','treatment']]).to_csv(out/'final_refit_hyperparameters.csv',index=False)
    columns=['province_id','province_name','region','covariate_year','treatment_year','outcome_year','treatment','outcome']
    ids=aligned[columns].copy()
    for c in ['covariate_year','treatment_year','outcome_year']:ids[c]=ids[c].astype(int)
    imp=SimpleImputer(strategy='median',keep_empty_features=True)
    z=imp.fit_transform(X[recommended])
    frame=pd.DataFrame(z,columns=recommended)
    pd.concat([ids,frame],axis=1).to_csv(out/'engineered_dataset.csv',index=False)
    pd.concat([ids,X[recommended]],axis=1).to_csv(out/'engineered_dataset_before_imputation.csv',index=False)
    rawcols=[c for c in aligned if c.startswith('rawlag__')]
    pd.concat([ids,aligned[rawcols]],axis=1).to_csv(out/'engineered_dataset_economic_scale.csv',index=False)
    scale=StandardScaler().fit(z)
    pd.concat([ids,pd.DataFrame(scale.transform(z),columns=recommended)],axis=1).to_csv(out/'engineered_dataset_standardized.csv',index=False)
    write_json(out/'preprocessing_config.json',dict(features=recommended,imputation='median fit on final full sample FOR HANDOFF ONLY; refit inside future training folds',median=imp.statistics_.tolist(),standard_mean=scale.mean_.tolist(),standard_scale=scale.scale_.tolist(),standardization='selection: X and target standardized independently in every training fold; RF/GRF inputs unscaled',log_rules='see transformation_ledger.csv',units='D: percentage points of state investment share; Y: real growth percentage points; theta: pp Y per 1pp D',original_scale_file='engineered_dataset_economic_scale.csv',primary_outcome=audit['outcome_definition']))
    # Add identifier/treatment/outcome dictionary rows alongside covariate definitions.
    extras=[]
    for name,definition,unit,timing,role in [('province_id','Mã tỉnh lịch sử','identifier','time-invariant','identifier'),('province_name','Tên tỉnh','text','time-invariant','identifier'),('region','Vùng kinh tế GSO','category','time-invariant','design context'),('treatment_year','Năm treatment','year','t','temporal index'),('outcome_year','Năm outcome','year','t+1','temporal index'),('covariate_year','Năm covariates','year','t-1','temporal index'),('treatment','100*invest_state/invest_total','%','t','continuous treatment'),('outcome','grdp_growth_index(t+1)-100','% growth','t+1','outcome')]:
        extras.append(dict(feature_name=name,definition=definition,unit=unit,measurement_time=timing,causal_role=role,source_variable=definition,transformation='see definition',economic_group='Analysis metadata',data_quality_status='observed; treatment interpretation/outcome choice require substantive sign-off'))
    pd.concat([dictionary,pd.DataFrame(extras)],ignore_index=True).to_csv(out/'data_dictionary.csv',index=False)
    fe_metrics=[]
    for method in final_sets:
        ss=[a['sets'][method] for a in details]
        fe_metrics.append(dict(feature_set=method,final_refit_n_features=len(final_sets[method]),mean_outer_n_features=float(np.mean([len(s) for s in ss])),feature_reduction_ratio=1-len(final_sets[method])/len(final_sets['full']),pairwise_jaccard_union_stability=jaccard_stability(ss),outcome_selection_jaccard=np.nan if method=='full' else jaccard_stability([a['details'][method]['outcome']['selected'] for a in details]),treatment_selection_jaccard=np.nan if method=='full' else jaccard_stability([a['details'][method]['treatment']['selected'] for a in details]),lasso_en_final_jaccard=len(set(final_sets['lasso'])&set(final_sets['elastic_net']))/len(set(final_sets['lasso'])|set(final_sets['elastic_net']))))
    pd.DataFrame(fe_metrics).to_csv(out/'feature_engineering_metrics.csv',index=False,na_rep='NA')
    comparison=[]
    for model,table,offset in [('DML',dml,1),('Causal Forest',cf,4)]:
        for j,method in enumerate(['full','lasso','elastic_net']):
            a=table[table.feature_set.eq(method)]
            primary=a.iloc[0]
            comparison.append(dict(experiment=f'E{offset+j}',model=model,feature_set=method,n=int(primary['n']),final_refit_n_features=len(final_sets[method]),mean_outer_n_features=float(np.mean([len(v['sets'][method]) for v in details])),estimate_primary_seed=primary.estimate,standard_error_primary_seed=primary.standard_error,ci_low_primary_seed=primary.ci_low,ci_high_primary_seed=primary.ci_high,estimate_second_seed=a.iloc[1].estimate,between_seed_effect_sd=float(a.estimate.std()),mean_outcome_rmse=float(a.outcome_rmse.mean()),mean_treatment_rmse=float(a.treatment_rmse.mean()),mean_reference_r_loss=float(a.r_loss.mean()),r_loss_seed_sd=float(a.r_loss.std()),inference='exploratory; province-cluster DML only; CF CI unavailable'))
    comparison=pd.DataFrame(comparison)
    comparison.to_csv(out/'experiment_comparison.csv',index=False,na_rep='NA')
    finalize(out,dictionary,recommended)
    kept=selections[selections.feature_name.isin(recommended)]
    explanation=['# Diễn giải kinh tế bộ biến đề xuất','', 'Các cơ chế `PLAUSIBLE` dưới đây là giả thuyết phân tích, chưa có bằng chứng nhân quả xác nhận cho tỉnh Việt Nam. `UNEXPLAINED` được để trống phần cơ chế. Tất cả biến kinh tế đo tại t−1; không có sector model. Hệ số nuisance không phải causal effects.','']
    for _,r in kept.iterrows():
        explanation.extend([f"## {r.feature_name}",f"- Định nghĩa: {r.definition}",f"- Nguồn: {r.source_variable}; đơn vị gốc: {r.unit}.",f"- Transformation: {r.transformation}; thời điểm: {r.measurement_time}.",f"- Vai trò đề xuất: {r.causal_role}; DAG group: {r.dag_node}.",f"- Bằng chứng thống kê: {r.statistical_reasoning}",f"- Economic reasoning ({r.economic_reasoning_status}): {r.economic_reasoning}",f"- Nguồn định nghĩa: {r.evidence_source}. Cơ chế chưa có nguồn thực nghiệm Việt Nam xác nhận.",''])
    unexplained=kept[kept.economic_reasoning_status.eq('UNEXPLAINED')].feature_name.tolist()
    explanation+=['## Tổng hợp biến UNEXPLAINED','',', '.join(unexplained) if unexplained else 'Không có trong bộ đề xuất.','', 'Mọi biến kinh tế vẫn cần causal review; lagging không tự xác nhận adjustment validity. Dữ liệu thu nhập/nghèo thiếu cách năm; median không phục hồi được xu hướng thật.']
    (out/'economic_interpretation.md').write_text('\n'.join(explanation),encoding='utf-8')
    from reports import build_reports
    build_reports(root,out,aligned,X,audit,cfg,comparison,pd.DataFrame(fe_metrics),kept)

if __name__=='__main__':
    import sys
    from data_pipeline import prepare
    root=Path(__file__).resolve().parents[1]
    out=root/'outputs/regularization_feature_engineering'
    cfg=json.loads((root/'config.json').read_text())
    a,X,di,ma,mo,au=prepare(root,out)
    state=json.loads((out/'evaluation_state.json').read_text())
    deliver(root,out,a,X,di,ma,mo,au,cfg,state['details'],state['fold_selections'],state['preprocessing'],state['final_sets'],state['final_details'],pd.read_csv(out/'dml_results.csv'),pd.read_csv(out/'causal_forest_results.csv'))
