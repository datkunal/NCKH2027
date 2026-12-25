"""Editable XeLaTeX report matching v1's 18-section Latin Modern presentation."""
from pathlib import Path
import shutil,subprocess,json,re
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def esc(value):
    s=str(value)
    return ''.join({'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in s)

def fmt(v):
    if pd.isna(v):return 'NA'
    if isinstance(v,(int,float,np.number)):return f'{v:.4f}'
    return esc(v)

def table(frame,caption,label='',long=False):
    spec='l'+'r'*(len(frame.columns)-1)
    if any(frame.iloc[:,j].dtype==object for j in range(1,len(frame.columns))):spec='l'*len(frame.columns)
    lines=[r'\begin{table}[htbp]\centering\small',r'\caption{'+caption+'}',r'\label{'+label+'}' if label else '',r'\resizebox{\linewidth}{!}{\begin{tabular}{'+spec+'}',r'\toprule',' & '.join(esc(c) for c in frame.columns)+r' \\ \midrule']
    lines += [' & '.join(fmt(v) for v in row)+r' \\' for row in frame.itertuples(index=False,name=None)]
    lines += [r'\bottomrule\end{tabular}}',r'\end{table}']
    return '\n'.join(lines)

def build_report(root,here,out,A,reviewed,primary,allresults,paired,sets,chosen,spec,unexplained):
    figures=out/'figures';figures.mkdir(exist_ok=True)
    shutil.copy2(root/'outputs/regularization_feature_engineering/figures/data_diagnostics.png',figures/'data_diagnostics.png')
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes=plt.subplots(1,2,figsize=(10,3.6))
    for ax,model in zip(axes,['DML','CF']):
        a=primary[primary.model.eq(model)]
        ax.bar(a.feature_set,a.r_loss,color=['#2563eb','#d97706','#059669']);ax.set_title(model);ax.set_ylabel('Shared-reference held-out R-loss');ax.tick_params(axis='x',rotation=12)
    fig.tight_layout();fig.savefig(figures/'r_loss_phase2.png',dpi=180);plt.close(fig)
    freq=pd.read_csv(out/'selection_frequency.csv');a=freq[freq.method.eq('elastic_net')&~freq.forced_design].sort_values('pure_union_frequency').tail(15)
    p=pd.read_csv(out/'primary/oof_predictions.csv')
    fig,axes=plt.subplots(1,2,figsize=(11,4))
    for method in ['full','lasso','elastic_net']:
        b=p[(p.seed==p.seed.min())&p.feature_set.eq(method)];axes[0].hist(b.cf_partial_slope,bins=18,alpha=.4,label=method)
    axes[0].legend(fontsize=8);axes[0].set_xlabel('OOF conditional partial slope');axes[0].set_ylabel('Province-year observations')
    axes[1].barh(a.feature_name.str.replace('lag__',''),a.pure_union_frequency,color='#059669');axes[1].set_xlabel('Pure EN union frequency (no forced insertion)');axes[1].set_xlim(0,1.05)
    fig.tight_layout();fig.savefig(figures/'heterogeneity_selection_phase2.png',dpi=180);plt.close(fig)
    # Within-scenario relative losses; do not compare absolute loss across changing samples.
    sensitivities=[]
    for scenario,part in allresults.groupby('scenario',sort=False):
        r=dict(Scenario=scenario,n=int(part.n.iloc[0]))
        for model in ['DML','CF']:
            b=part[part.model.eq(model)].set_index('feature_set')
            for m in ['lasso','elastic_net']:r[f'{model} {m} %']=100*(b.loc[m,'r_loss']/b.loc['full','r_loss']-1)
        sensitivities.append(r)
    sens=pd.DataFrame(sensitivities)
    sens.to_csv(out/'sensitivity_relative_loss.csv',index=False)
    cal=pd.read_csv(out/'cf_calibration_investigation.csv')
    nuisance=primary[primary.model.eq('DML')][['feature_set','outcome_rmse','outcome_mae','treatment_rmse','treatment_mae','residual_treatment_sd']].copy()
    nuisance.columns=['Features','RMSE Y','MAE Y','RMSE D','MAE D','Residual SD D']
    stab=pd.read_csv(out/'pure_selection_stability.csv')
    data=primary[['experiment','model','feature_set','mean_p','outcome_rmse','treatment_rmse','r_loss']].copy()
    data.columns=['Exp.','Model','Features','Mean p','RMSE Y','RMSE D','R-loss']
    effects=primary[['experiment','slope_seed1','se_seed1','ci_low','ci_high','slope_seed2']].copy()
    effects.columns=['Exp.','Slope seed 1','SE','CI lower','CI upper','Slope seed 2']
    metric=pd.DataFrame([dict(Features=m,Final_p=len(cols),Reduction=1-len(cols)/len(sets['full'])) for m,cols in sets.items()])
    dif=paired[['model','feature_set','paired_loss_difference','relative_difference','relative_ci_low','relative_ci_high']].copy()
    for col in ['relative_difference','relative_ci_low','relative_ci_high']:dif[col]*=100
    dif.columns=['Model','Features','Delta R','Relative %','CI low %','CI high %']
    oldnew=pd.read_csv(out/'phase1_phase2_common_reference_comparison.csv').pivot(index=['model','feature_set'],columns='phase',values='common_r_loss').reset_index()
    selected=reviewed[reviewed.feature_name.isin(sets[chosen])]
    listed='\n'.join(r'\item \path{'+n+'}' for n in sets[chosen] if not n.startswith(('region_','treatment_year_')))
    names14=reviewed[reviewed.prior_en_selected & reviewed.original_feature.isin(['sex_ratio','birth_rate','death_rate','tfr','out_migration_rate','literacy_rate','fdi_projects','firm_profit','industrial_production_index','freight','housing_floor_area','fixed_phone_subs','vaccination_rate','grdp_deflator'])]
    rows14=[]
    for r in names14.itertuples():rows14.append(r'\path{'+r.feature_name.replace('lag__','')+'} & '+esc(r.unit)+' & '+esc(r.economic_reasoning_status)+' & '+('Candidate; review' if r.phase2_eligible else 'Quarantine')+r' \\')
    statustable=r'''\begin{longtable}{p{.08\linewidth}p{.22\linewidth}p{.61\linewidth}}
\toprule WP & Trạng thái & Kết quả và giới hạn còn lại \\ \midrule\endhead
1 & REQUIRES HUMAN CONFIRMATION & Đã kiểm tra mã, đơn vị, mẫu số và range; giữ D/Y. Mentor cần chốt intervention và causal estimand.\\
2 & PARTIALLY COMPLETED & Audit critical đã chạy; 1.458 chỉ tiêu đã catalog-screen, bổ sung CT0009 có review. Chưa xác minh nguyên nhân từng revision trên bản in và publication vintage.\\
3 & PARTIALLY COMPLETED & Review mọi candidate, 14 biến cũ, protected core, quarantine và DAG hai cấp hoàn tất về engineering; causal edges và mandatory economic core chưa được duyệt.\\
4 & COMPLETED & Nested selection hai tasks, solver logs, imputation/scaling training-only, pure outcome/treatment/union stability và provenance folds đã chạy.\\
5 & COMPLETED & Chạy E1--E6 cho hai seed, fixed architectures, shared reference residuals, metrics theo seed/fold và paired cluster analysis.\\
6 & PARTIALLY COMPLETED & Đã chạy loại preliminary, discrepancies, flagged breaks, missingness 40/80\%, temporal holdout, overlap và calibration checks. Chưa có richer lags, panel-aware alternative hay inference hoàn chỉnh cho CF.\\
7 & PARTIALLY COMPLETED & Ba datasets/manifests, raw/refit distinction, configs và report v2 được đóng băng; lựa chọn chính thức cần mentor xác nhận tolerance và causal specification.\\
\bottomrule\end{longtable}'''
    template=LATEX
    replacements={
      '@@PRIMARY@@':table(data,'Kết quả Phase 2 trung bình hai seed; cùng sample và reference residuals trong mỗi model.','tab:main'),
      '@@EFFECTS@@':table(effects,'Slope theo seed. Đơn vị: điểm phần trăm tăng trưởng trên một điểm phần trăm tỷ trọng vốn; CI/SE tại seed thứ nhất.'),
      '@@NUISANCE@@':table(nuisance,'Nuisance prediction và residual treatment variation, trung bình hai seed. Các metrics này được dùng chung cho DML/CF.'),
      '@@COUNTS@@':table(metric,'Số biến final refit và tỷ lệ giảm chiều so với Full của Phase 2.'),
      '@@STABILITY@@':table(stab[['method','task','pure_jaccard','pure_unforced_jaccard','mean_selected']],'Stability thuần: trung bình Jaccard qua 15 cặp của sáu outer fits. Cột unforced còn bỏ cả protected controls/moderators tự có hệ số khác 0.'),
      '@@PAIRED@@':table(dif,'Paired R-loss differences với province bootstrap trên fixed OOF predictions. CI là conditional, không phải formal non-inferiority.'),
      '@@COMMON@@':table(oldnew,'Đối chiếu Phase 1/2 trên cùng Phase 2 reference residuals, cùng 504 quan sát và hai seed. Không so sánh raw R-loss dùng reference khác nhau.'),
      '@@SENSITIVITY@@':table(sens,r'Sensitivity: loss tăng (\%) so với Full trong cùng scenario; n là số test observations. Không so sánh absolute loss giữa những sample khác nhau.'),
      '@@CALIBRATION@@':table(cal[['seed','feature_set','original_calibration','original_se','within_fold_calibration','within_fold_se']],'Calibration gốc và kiểm tra within-fold/fold-by-residual, SE cụm tỉnh; diagnostic này không thay đổi forest.'),
      '@@REVIEW14@@':'\n'.join(rows14),
      '@@SELECTED@@':listed,
      '@@CHOSEN@@':esc(chosen), '@@NSELECTED@@':str(len(sets[chosen])), '@@NFULL@@':str(len(sets['full'])), '@@NLASSO@@':str(len(sets['lasso'])), '@@NEN@@':str(len(sets['elastic_net'])),
      '@@NUNEXPLAINED@@':str(len(unexplained)), '@@UNEXPLAINED@@':', '.join(r'\path{'+n+'}' for n in unexplained) or 'không có trong bộ refit đề xuất',
      '@@STATUS@@':statustable,
      '@@PRIMARY_WINNER@@':esc(primary.loc[primary.model.eq('DML')].sort_values('r_loss').iloc[0].feature_set),
      '@@CF_WINNER@@':esc(primary.loc[primary.model.eq('CF')].sort_values('r_loss').iloc[0].feature_set),
      '@@CORE@@':'\n'.join(r'\item \path{'+n+'}' for n in spec['mandatory_economic_assumed']),
      '@@NQUARANTINE@@':str(len(spec['quarantined'])),
      '@@NUNIVERSE@@':str(int(reviewed.phase2_eligible.sum()))}
    sense=sens.set_index('Scenario')
    replacements['@@SENS_FINDINGS@@']=r'''Kết quả cụ thể: bỏ sơ bộ cho Lasso thay đổi loss DML %.4f\%%, CF %.4f\%% so với Full trên 384 observations. Bỏ tám discrepancies: tương ứng %.4f\%% và %.4f\%% trên 496 observations. Bỏ flagged treatment/outcome breaks giữ 482 observations; đây là flags được xác nhận trong CSV, chưa phải nguyên nhân revision được xác minh. Ngưỡng missing 40\%% cho cùng kết quả primary; 80\%% cho thay đổi nhỏ trong lựa chọn/prediction nhưng không loại bỏ các giới hạn về dữ liệu.

Temporal holdout khó hơn: Lasso có relative loss DML %.4f\%%, CF %.4f\%%; Elastic Net %.4f\%% và %.4f\%%. CF temporal losses vượt tolerance primary 2\%% của cả hai bộ giảm chiều. Do đó không gọi Lasso là một lựa chọn robust duy nhất cho dự báo năm mới. Chênh lệch primary nhỏ không bảo đảm generalization theo thời gian. PLR Full trong temporal holdout còn đổi dấu so với primary, trong khi hai compact sets không đổi cùng cách; đây là sensitivity bất lợi cho diễn giải ổn định, không là lý do chọn bộ biến theo dấu.'''%(sense.loc['no_preliminary','DML lasso %'],sense.loc['no_preliminary','CF lasso %'],sense.loc['no_growth_discrepancies','DML lasso %'],sense.loc['no_growth_discrepancies','CF lasso %'],sense.loc['temporal_holdout','DML lasso %'],sense.loc['temporal_holdout','CF lasso %'],sense.loc['temporal_holdout','DML elastic_net %'],sense.loc['temporal_holdout','CF elastic_net %'])
    replacements['@@CAL_FINDINGS@@']=r'''Ở Phase 2, cả sáu global coefficients và sáu within-fold coefficients vẫn âm. Global nằm trong [%.3f, %.3f], within-fold [%.3f, %.3f]; WLS equivalence error lớn nhất %.2e. Kiểm tra không phát hiện lỗi đại số trong implementation gốc; centering/fold offsets không đủ giải thích hoặc sửa dấu âm. Sample nhỏ, nuisance errors hoặc tín hiệu heterogeneity yếu là những khả năng chưa được xác minh, không được báo là nguyên nhân kinh tế đã xác định. Forest vẫn không được dùng để xếp hạng chính sách.'''%(cal.original_calibration.min(),cal.original_calibration.max(),cal.within_fold_calibration.min(),cal.within_fold_calibration.max(),cal.wls_equivalence_max_error.max())
    for key,value in replacements.items():template=template.replace(key,value)
    assert '@@' not in template
    tex=out/'feature_engineering_report_v2.tex';tex.write_text(template,encoding='utf-8')
    for passno in [1,2]:
        result=subprocess.run(['xelatex','-interaction=nonstopmode','-halt-on-error',tex.name],cwd=out,text=True,capture_output=True)
        (out/'logs'/f'xelatex_pass{passno}.log').write_text(result.stdout+'\n'+result.stderr)
        if result.returncode:raise RuntimeError('XeLaTeX compilation failed; see logs/xelatex_pass%d.log'%passno)
    # Keep the historical v2 report next to its assets; final report lives in reports/.
    for suffix in ['aux','out','log']:
        (out/f'feature_engineering_report_v2.{suffix}').unlink(missing_ok=True)

LATEX=r'''\documentclass[11pt,a4paper]{article}
\usepackage[margin=22mm]{geometry}
\usepackage{fontspec}
\setmainfont{Latin Modern Roman}
\setsansfont{Latin Modern Sans}
\setmonofont[Scale=MatchLowercase]{Latin Modern Mono}
\usepackage{amsmath,amssymb,booktabs,longtable,tabularx,graphicx,float,enumitem}
\usepackage[hidelinks,unicode]{hyperref}
\setlength{\parskip}{3pt}
\setlength{\emergencystretch}{3em}
\setlist[itemize]{nosep,leftmargin=1.5em}
\setlist[enumerate]{leftmargin=1.8em}
\renewcommand{\figurename}{Hình}
\renewcommand{\tablename}{Bảng}
\renewcommand{\refname}{Tài liệu tham khảo}
\title{Regularization-based Feature Engineering\\và đánh giá nhân quả thăm dò}
\author{}
\date{25/12/2026}
\begin{document}
\maketitle
\noindent Nhánh: \texttt{regularization}. Báo cáo v2, Phase 2. Dữ liệu thực; không sinh kết quả giả. Đã thực thi sáu primary experiments và các sensitivity; causal interpretation vẫn phụ thuộc những giả định chưa được mentor phê duyệt.

\noindent Bản v2 giữ cấu trúc 18 mục, Latin Modern typography, công thức đánh số, bảng học thuật, captions và các đoạn \textbf{Giải thích}, \textbf{Lưu ý}, \textbf{Công việc tiếp theo} của v1. Không tìm thấy LaTeX source v1 trong workspace; source v2 được dựng lại theo PDF tham chiếu, không khẳng định khôi phục nguyên source hoặc pagination. Dữ liệu gốc và toàn bộ artifacts Phase 1 được bảo toàn bằng SHA-256.

\section{Bài toán và mục tiêu}
Đánh giá sự liên quan đã điều chỉnh giữa tỷ trọng vốn đầu tư thực hiện của khu vực Nhà nước tại tỉnh $i$, năm $t$, với tăng trưởng GRDP thực tổng thể năm $t+1$. Đơn vị duy nhất là tỉnh--năm, không chia mô hình hay outcome theo ngành. Các chỉ tiêu ngành chỉ là covariates của toàn tỉnh. Nhiệm vụ là xây bộ đầu vào có thể diễn giải, kiểm soát timing, lưu causal assumptions và đánh giá trade-off giữa giảm chiều với downstream loss. DML và CF giữ nguyên architectures, không được fine-tune để tạo kết quả thuận lợi.

Phase 2 không mặc định bảo vệ danh sách 43 biến Elastic Net cũ. Rà soát causal roles trước selection tạo một universe mới; ba phương pháp Full/Lasso/EN cùng dùng universe, sample và evaluation protocol đó. Protected economic core và loss tolerance được ghi trước vòng chạy mới, nhưng chỉ là provisional, không phải preregistration độc lập với hiểu biết Phase 1.

\noindent\textbf{Giải thích.} Ba câu hỏi vẫn là: giảm được bao nhiêu biến; còn dự báo được cả $Y$ lẫn $D$ không; và chất lượng residual fit còn được duy trì khi downstream models cố định không. Causal admissibility, temporal validity và khả năng diễn giải phải được xem trước hoặc song song với predictive performance.

\noindent\textbf{Lưu ý.} Prediction tốt, loss thấp và selection ổn định không chứng minh causal identification. Đặc biệt, tỷ trọng đầu tư là exposure tổng hợp, chưa mô tả một can thiệp duy nhất.

\noindent\textbf{Công việc tiếp theo.} Engineering và empirical evaluation đã thực hiện; mentor cần xác nhận protected economic core, intervention và mức loss tolerance trước khi gọi đây là adjustment set chính thức.

\section{Đặc điểm và chất lượng dữ liệu}
Panel gốc có 630 quan sát, 97 cột, 63 tỉnh theo địa giới lịch sử trong 2015--2024; balanced panel và không trùng khóa. Có 87 biến kinh tế đã tổ chức trong panel, danh mục long-format gồm 1.458 chỉ tiêu. Bảo toàn mẫu primary 504 quan sát để đối chiếu Phase 1. Audit Phase 2 xuất missingness theo biến/tỉnh/năm, near-constant features, nhóm tương quan, mẫu số ratio, source/series-break flags và data provenance.

Toàn bộ 1.458 chỉ tiêu đã catalog-screen theo định nghĩa, đơn vị, coverage và flags; đây không phải substantive causal approval cho mọi chỉ tiêu. Chỉ thêm tỷ trọng đất nông nghiệp $100\times\mathrm{CT0009}/\mathrm{CT0008}$ ở $t-1$ sau khi kiểm tra cùng đơn vị nghìn ha, không trùng khóa, coverage và range. Không tự động đưa toàn bộ long-format vào mô hình.

Có @@NQUARANTINE@@ candidate được quarantine trước selection vì chưa rõ causal role hoặc tính so sánh. Trong đó historical growth từ levels có vấn đề tương thích đã đo được, nên dùng official growth index; GRDP net taxes có source convention cần review. Các proxy nhân khẩu/y tế/điện thoại yếu không được gọi là causal confounders đã xác nhận. Universe còn @@NUNIVERSE@@ cột, Full final có @@NFULL@@ cột sau fold-local eligibility. Thu nhập và nghèo vẫn thiếu nhiều, không được median ``khôi phục'' thành thông tin thật.

\noindent\textbf{Giải thích.} Balanced panel chỉ có nghĩa mỗi tỉnh có đủ 10 dòng, $63\times10=630$, không phải mọi ô đều được quan sát. Missingness của feature $j$ là
\[r_{\mathrm{miss},j}=\frac1n\sum_{k=1}^n\mathbf1\{x_{kj}\text{ bị thiếu}\}.\]
Near-constant audit dùng tỷ trọng giá trị phổ biến từ 95\%; đây là mô tả, không tự xóa biến nếu kinh tế hoặc design đòi giữ. Correlated groups là connected components của các cặp $|r|\geq0.95$, không phải nhóm causal hay sector models.

\noindent\textbf{Lưu ý.} 120 outcome sơ bộ và tám growth discrepancies được xác nhận từ artifacts, nhưng nguyên nhân revision và publication vintage chưa được chứng minh độc lập bằng bản in. Source switch là thông tin quan sát được, không tự là nguyên nhân đã xác minh.

\noindent\textbf{Công việc tiếp theo.} Critical audit và long-catalog screen đã hoàn thành; cần đối chiếu bản in/revision notes cho các trường hợp bất nhất và tìm vintage thực nếu chuyển sang prospective claims. Các biến long-format còn lại không được tự nhận đã review nhân quả đầy đủ.

\section{Treatment và outcome}
Gọi $I^S_{it}$ là vốn đầu tư thực hiện khu vực Nhà nước (CT0376), $I^A_{it}$ là tổng vốn đầu tư thực hiện trên địa bàn (CT0375). Cả hai cùng giá hiện hành, tỷ đồng, được đối chiếu catalog và source observations. Mẫu số dương và tỷ trọng hợp lệ trong $[0,100]$; giữ định nghĩa Phase 1:
\begin{equation}D_{it}=100\frac{I^S_{it}}{I^A_{it}}.\end{equation}
Tăng từ 25 lên 26 là một điểm phần trăm, không phải tăng 1\% tương đối. Vốn khu vực Nhà nước rộng hơn chi đầu tư từ ngân sách; không quy đổi slope này thành hiệu quả một lượng chi ngân sách cố định. Tỷ trọng tăng có thể do vốn Nhà nước tăng hoặc vốn ngoài Nhà nước giảm, hoặc cả hai. Giả định consistency đòi mô tả cơ chế can thiệp; mentor chưa chốt intervention mapping.

CT0064 là chỉ số phát triển GRDP tổng thể theo giá so sánh 2010. Outcome chính giữ nguyên:
\begin{equation}Y_{i,t+1}=\operatorname{GRDPGrowthIndex}_{i,t+1}-100.\end{equation}
Đây là tăng trưởng GRDP thực tổng thể, không phải GRDP/người hay một outcome theo ngành. Công thức đối chiếu là
\begin{equation}Y^{\mathrm{levels}}_{i,t+1}=100\left(\frac{\mathrm{GRDP}^{\mathrm{real}}_{i,t+1}}{\mathrm{GRDP}^{\mathrm{real}}_{it}}-1\right).\end{equation}
Tám quan sát có $|\Delta_{it}|>5$ điểm phần trăm, với $\Delta_{it}=Y_{i,t+1}-Y^{\mathrm{levels}}_{i,t+1}$; lớn nhất 62,21. V1 đã có một câu thiếu dấu giá trị tuyệt đối khi mô tả ngưỡng; v2 dùng đúng điều kiện tuyệt đối của implementation. Bảng chi tiết xuất tỉnh, năm, cả hai growth, signed/absolute difference, source và flags, không bịa giá trị sửa.
\begin{figure}[htbp]\centering\includegraphics[width=.94\linewidth]{figures/data_diagnostics.png}\caption{Treatment và đối chiếu official growth với level-derived growth; sample primary không đổi so với Phase 1.}\end{figure}

\noindent\textbf{Giải thích.} Chỉ số 107,3 tương ứng tăng trưởng 7,3\%. Các số hạng levels qua hai vintage không tương thích có thể tạo apparent growth lớn dù chỉ số chính thức ổn định. Vì vậy audit không tự thay outcome. PLR trả adjusted projection slope; CF trả conditional partial slopes. Chỉ dưới các điều kiện nhận dạng phù hợp mới diễn giải như tác động nhân quả.

\noindent\textbf{Lưu ý.} Official không đồng nghĩa không có sai số; công thức audit là kiểm tra số liệu, còn sensitivity loại các dòng bất nhất là thực nghiệm bổ sung riêng đã chạy. Tài liệu thống kê hiện hành \cite{gso} hỗ trợ ranh giới khái niệm, không chứng minh vintage cho từng số liệu lịch sử.

\noindent\textbf{Công việc tiếp theo.} Verification mã/đơn vị/range đã hoàn thành. Cần mentor xác nhận can thiệp tỷ trọng, choice CT0064 và cách xử lý revision; trạng thái không được nâng thành nhóm đã phê duyệt.

\section{Temporal alignment}
Ghép exact keys $(i,t-1),(i,t),(i,t+1)$, không dùng dòng kế tiếp để mặc định năm kế tiếp. Bỏ 63 dòng $t=2015$ thiếu covariates 2014 và 63 dòng $t=2024$ chưa có outcome 2025. Primary vẫn có $n=504$, treatment 2016--2023, outcome 2017--2024; các sensitivity dùng subsets được ghi rõ. Covariates kinh tế chỉ ở $t-1$; không đưa $t+1$, numerator/denominator của treatment tại $t$, hay GRDP tại $t$ làm controls.
\[\underbrace{X_{i,t-1}}_{\text{Covariates}}\quad\longrightarrow\quad\underbrace{D_{it}}_{\text{Treatment}}\quad\longrightarrow\quad\underbrace{Y_{i,t+1}}_{\text{Outcome}}.\]
Sơ đồ là thứ tự thời gian, không tự xác nhận causal edges. Năm lịch và vùng là design controls đã biết, không phải phản ứng kinh tế sau treatment.

\noindent\textbf{Giải thích.} Treatment 2020 với outcome 2021 chỉ dùng economic covariates 2019. Các kiểm tra tự động đối chiếu khóa và phép biến đổi với nguồn, cũng như provenance train/test của selection, imputation và nuisance. Trong temporal holdout, train $t\leq2020$, embargo $t=2021$, test $t\geq2022$; 315 dòng training, 126 dòng test. Outcomes training kết thúc 2021, trước outcomes test 2023--2024.

\noindent\textbf{Lưu ý.} Dữ liệu hồi tố không chứng minh giá trị đã được công bố vào cuối năm tham chiếu. Temporal holdout là historical internal sensitivity, không phải untouched external validation vì specification đã được phát triển trên cùng lịch sử.

\noindent\textbf{Công việc tiếp theo.} Automated timing/leakage checks đã chạy. Publication-vintage validation và richer pre-treatment history còn cần dữ liệu hoặc công việc bổ sung; không gọi những kiểm tra chưa chạy là kết quả mới.

\section{Cơ sở phương pháp}
Tang và Zhou \cite{tang} cung cấp ví dụ Lasso-CV/Elastic Net-CV kết hợp DML ở cấp địa phương. Adaptation hiện tại dùng hồi quy continuous treatment, không sao chép nội suy toàn panel, policy treatment nhị phân hoặc kết quả gốc. Ahrens và cộng sự \cite{ahrens}, bản local v2, cung cấp PLR partialling-out và orthogonal score. Stetter và cộng sự \cite{stetter}, bản tác giả, nhấn mạnh contextual predictors theo cơ chế và thông tin trước treatment. Rehill \cite{rehill} phân biệt nhận dạng, estimation và diễn giải heterogeneity. EconML \cite{econml} cung cấp implementation continuous-treatment local moments đã sử dụng, không phải framework mới.

Rà soát kinh tế bổ sung dùng World Bank/MPI Vietnam 2035 và World Bank Viet Nam 2045 \cite{wb2035,wb2045}: bối cảnh urbanization, kỹ năng, public goods và khả năng phân bổ/triển khai đầu tư địa phương. Những nguồn này không chứng minh riêng từng feature là confounder hoặc từng edge đúng ở mẫu này. Định nghĩa từng biến được kiểm tra bằng GSO catalog, cơ chế mới được đánh dấu hypothesis.

\noindent\textbf{Giải thích.} Regularization giải quyết dự báo và sparsity; DML giảm nhạy bậc nhất đối với nuisance error; CF ước lượng local slopes. Union hai nuisance selections, protected core, quarantine, thresholds và split strategy là engineering/design choices, không phải theorem mới từ các paper.

\noindent\textbf{Lưu ý.} Không dùng paper như nguồn blanket cho mọi causal role. Khác biệt giữa binary policy effects và continuous compositional exposure phải được duy trì trong estimand và diễn giải.

\noindent\textbf{Công việc tiếp theo.} Apply/adapt ledger và primary source notes đã có. Cần mentor đánh giá các cơ chế ở Việt Nam; chưa có theoretical hay empirical proof cho adjustment sufficiency của mẫu tỉnh này.

\section{Initial DAG và giả định}
Initial high-level DAG tiếp tục dùng bối cảnh $X_{i,t-1}$, lịch sử $H_{i,t-1}$, region/calendar controls $C_{it}$, unobserved shocks $U$ và mediator sau treatment $M$. Candidate paths $D\leftarrow X\rightarrow Y$ và $D\leftarrow H\rightarrow Y$ giải thích tại sao cần adjustment; $D\leftarrow U\rightarrow Y$ có thể còn mở. Không kiểm soát $M$ khi nhắm tác động tổng.
\begin{figure}[htbp]\centering\includegraphics[width=.94\linewidth]{dag/initial_dag.png}\caption{Initial high-level DAG giữ các giả định Phase 1, không dùng correlation để học causal edges.}\end{figure}
Phase 2 bảo vệ mười economic variables trước selection theo một giả định làm việc: mức phát triển, tăng trưởng lịch sử, dân số, đô thị hóa, kỹ năng, fiscal capacity, cường độ đầu tư, treatment history và cơ cấu sản xuất. Danh sách cụ thể:
\begin{itemize}@@CORE@@\end{itemize}
Cùng với 12 design controls, đây là protected core. Chưa có economic confounder được mentor xác nhận; không đổi trạng thái ``assumed'' thành ``confirmed'' vì nó được forced vào mô hình.

\noindent\textbf{Giải thích.} Confounder ảnh hưởng cả $D$ và $Y$; prognostic variable chủ yếu dự báo $Y$; moderator làm conditional slope khác nhau; mediator nằm trên đường từ treatment đến outcome; collider nhận ảnh hưởng từ hai nguyên nhân. Treatment history có thể vừa dự báo allocation vừa phản ánh carryover. Các roles không suy ra từ hệ số Regularization. Điều kiện cần xem xét gồm
\begin{itemize}
\item Conditional exchangeability: $Y(d)\perp D\mid X,C,H$, nếu adjustment đủ.
\item Positivity: có conditional treatment variation quanh dose muốn so sánh; không dùng binary propensity score để mô tả continuous support.
\item Consistency: intervention cho tỷ trọng phải đủ rõ; no interference không tự đúng khi đầu tư có spillover liên tỉnh.
\end{itemize}

\noindent\textbf{Lưu ý.} Bảo vệ thêm core là sensitivity đối với omitted confounding, không giải quyết hidden confounding. Các proxy có causal roles chưa rõ được quarantine hoặc đánh dấu review, không ép mọi selected feature vào causal edge.

\noindent\textbf{Công việc tiếp theo.} Role specification và detailed graph đã xây trước selection; mentor cần duyệt protected core và những backdoor paths còn mở. Region/year không thay province fixed effects.

\section{Preprocessing}
Giữ các phép biến đổi đã đúng: $x\mapsto\log(1+x)$ cho levels không âm, signed-log $\operatorname{sgn}(x)\log(1+|x|)$ cho firm profit và registered FDI, rate/index giữ nguyên. Signed-log bảo toàn khoản lỗ hoặc điều chỉnh âm; không tự biến total profit thành rate. Các ratio ngành vẫn là contextual covariates của toàn tỉnh, không là sector models. Mẫu số population, GRDP, employed, teachers, total investment và area được audit; CT0009/CT0008 cùng đơn vị.

Trong mỗi training fold, eligibility dùng missingness tối đa 60\% và hơn một giá trị phân biệt; protected controls được giữ theo thiết kế. Median và standardization chỉ học từ training. Cả $X$ và nuisance target được chuẩn hóa khi chọn Lasso/EN:
\[z_{kj}=\frac{x_{kj}-\widehat\mu_{j,\mathrm{train}}}{\widehat\sigma_{j,\mathrm{train}}}.\]
RF/GRF dùng input đã impute, không scaling. Không PCA, latent representation hay nội suy qua thông tin tương lai. Sensitivity missingness dùng 40\% và 80\%, giữ nguyên toàn bộ baseline learner settings.

\noindent\textbf{Giải thích.} Log1p nén quy mô trong đơn vị nguồn và nhận giá trị 0. Transformation ledger ghi công thức, numerator/denominator, đơn vị, timing và eligibility sau review. Bản raw economic values và cấu hình imputation được giữ riêng để kiểm tra.

\noindent\textbf{Lưu ý.} Ngưỡng missing là engineering decision, không phải định lý. Median không phục hồi xu hướng bị thiếu theo năm. Nếu một confounder thật sự quan trọng thiếu dữ liệu, cần bổ sung nguồn chứ không chỉ dùng penalization hoặc imputation để tuyên bố đã kiểm soát.

\noindent\textbf{Công việc tiếp theo.} Fold-local preprocessing và denominator audit đã chạy. Cần dữ liệu bổ sung cho income/poverty và review vintage; richer history là Priority 2 chưa thực hiện.

\section{Regularization-based selection}
Cho matrix chuẩn hóa $Z\in\mathbb R^{n_{\mathrm{tr}}\times p}$, target chuẩn hóa $z$, intercept $b_0$ và hệ số $b$, giải
\begin{equation}\min_{b_0,b}\frac{1}{2n_{\mathrm{tr}}}\|z-b_0\mathbf1-Zb\|_2^2+\alpha\left(\rho\|b\|_1+\frac{1-\rho}{2}\|b\|_2^2\right).\end{equation}
Lasso có $\rho=1$, EN khảo sát $\rho\in\{0.2,0.5,0.8\}$. Giữ grid chín alpha từ 1 đến 0,002, inner grouped 3-fold CV riêng cho
\[\ell(X)=E[Y\mid X],\qquad m(X)=E[D\mid X].\]
$S_Y,S_D$ chứa coefficient chuẩn hóa có $|b_j|>10^{-6}$. Sau đó
\begin{equation}S=S_Y\cup S_D\cup C\cup H_{\mathrm{protected}}\cup Q.\end{equation}
$C$ là design controls, $H_{\mathrm{protected}}$ ở đây ký hiệu protected economic core (không chỉ treatment history), $Q$ là moderators prespecified. Năm moderators thuộc core, không tự cộng thêm năm inputs ngoài union.

Solver giữ 50.000 iterations, tolerance $10^{-5}$; alpha/rho không hội tụ ở bất kỳ inner fold bị loại. Logs giữ dual gaps và iteration counts. Hyperparameters không được điều chỉnh theo slope hay p-value. Mandatory variables vẫn \emph{được penalize} trong predictive regression hiện tại; chúng được forced lại khi tạo downstream sets. Đây không phải unpenalized glmnet hay post-double-selection theorem.

Pure Jaccard được tính cho outcome, treatment và union hệ số khác 0, trước forced insertion:
\begin{equation}J(A,B)=\frac{|A\cap B|}{|A\cup B|}.\end{equation}
Giá trị báo cáo là trung bình 15 cặp của sáu fits; còn có cột unforced bỏ cả protected variables khỏi tập coefficient-selected để tách ảnh hưởng chúng. Frequencies cũng báo riêng ba tasks. Với $a_k,\hat a_k$ là target và prediction ngoài mẫu:
\begin{equation}\mathrm{MSE}=N^{-1}\sum_{k=1}^N(a_k-\hat a_k)^2,\end{equation}
\begin{equation}\mathrm{RMSE}=\sqrt{\mathrm{MSE}},\end{equation}
\begin{equation}\mathrm{MAE}=N^{-1}\sum_{k=1}^N|a_k-\hat a_k|.\end{equation}
@@STABILITY@@

\noindent\textbf{Giải thích.} $L_1$ tạo sparsity, $L_2$ ổn định trong nhóm tương quan; $\alpha$ điều khiển mức phạt, $\rho$ tỷ trọng hai penalty. $S_Y$ và $S_D$ cần tách vì một feature dự báo treatment mạnh nhưng outcome yếu vẫn có thể quan trọng trong adjustment. Union không bảo đảm đủ confounders. RMSE nhạy sai số lớn, MAE là sai số tuyệt đối trung bình; đơn vị là điểm phần trăm của $Y$ hoặc $D$ trên thang gốc.

\noindent\textbf{Lưu ý.} Forced retention không được xem là 100\% selection frequency. Lasso/EN có thể đổi đại diện giữa những features tương quan; coefficient nuisance không phải causal effect.

\noindent\textbf{Công việc tiếp theo.} Các đầu ra fold-local, solver, coefficients, pure stability và OOF đã thực thi. Nếu mentor thay đổi protected core hoặc universe, cần chạy lại cả ba sets trên cùng specification.

\section{Baseline DML}
Giữ PLR partialling-out:
\begin{equation}Y=\theta D+g(X)+\varepsilon,\qquad E[\varepsilon\mid D,X]=0,\end{equation}
\begin{equation}D=m(X)+\nu,\qquad E[\nu\mid X]=0.\end{equation}
Với $k(j)$ là fold chứa $j$, các OOF residuals là
\begin{equation}u_j=Y_j-\widehat\ell^{(-k(j))}(X_j),\end{equation}
\begin{equation}v_j=D_j-\widehat m^{(-k(j))}(X_j).\end{equation}
\begin{equation}\widehat\theta=\frac{\sum_jv_ju_j}{\sum_jv_j^2},\end{equation}
\begin{equation}\psi_j(\theta)=v_j(u_j-\theta v_j).\end{equation}
Learners cho cả hai nuisances giữ RF 120 cây, min leaf 10, depth 6; không tuning downstream. Với $G$ cụm tỉnh, sandwich:
\begin{equation}\widehat{\mathrm{SE}}^2=\frac{G}{G-1}\frac{\sum_{g=1}^G(\sum_{j\in g}\psi_j(\widehat\theta))^2}{(\sum_jv_j^2)^2}.\end{equation}
CI dùng $t_{G-1,0.975}$, $G=63$ ở primary. Residual variation và support theo tỉnh/năm được xuất, tránh chỉ nhìn RMSE treatment.

\noindent\textbf{Giải thích.} $\ell$ là conditional mean outcome, khác structural $g$; $m$ là conditional mean treatment. Orthogonality giảm độ nhạy bậc nhất với nuisance errors dưới assumptions, không xử lý unobserved confounding. Pooled score slope không dùng làm held-out prediction cho R-loss; slope dự báo test được ước lượng chỉ từ training residuals.

\noindent\textbf{Lưu ý.} Khi heterogeneous effects, PLR có thể là residual-variance-weighted slope, không nhất thiết bằng mean CF slope. Region/calendar controls không thay province FE; clustered CI chưa bao phủ common/spatial shocks. CI giao 0 không chứng minh effect bằng 0.

\noindent\textbf{Công việc tiếp theo.} Residual/support audit và seed/fold sensitivity đã chạy. Panel-aware alternative và spatial/common-shock inference còn PENDING; không điều chỉnh specification để tạo significance.

\section{Baseline Causal Forest}
Giữ EconML 0.16.0, 400 cây, honest splitting, min leaf 12, depth 5, max\_features=sqrt, max\_samples=0.45, min\_var\_fraction\_leaf=0.01, inference=False và fit\_intercept=False. Local moment:
\begin{equation}E[v\{u-\tau(X)v\}\mid X]=0.\end{equation}
Nuisance residuals của training forest được inner cross-fit, selection học lại trong mỗi inner-training subset; outer evaluation không tham gia vào own fit. Controls và moderators cùng nằm trong $X$ của implementation, chưa tách riêng.

\noindent\textbf{Giải thích.} Nếu $E[v^2\mid X=x]>0$, local partial slope là $\tau(x)=E[vu\mid X=x]/E[v^2\mid X=x]$. Honesty tách chọn cấu trúc cây khỏi estimation, không tự giải quyết province dependence. Mean predicted slope chỉ được diễn giải causal dưới exchangeability và locally linear response với treatment liên tục.

\noindent\textbf{Lưu ý.} CF SE/CI vẫn NA vì row-level honesty không phải cluster-aware forest inference. Không dùng dispersion của predicted slopes làm bằng chứng causal heterogeneity hay xếp hạng chính sách.

\noindent\textbf{Công việc tiếp theo.} Calibration đã được kiểm tra bằng hồi quy weighted độc lập và within-fold diagnostics, không fine-tune forest để đổi dấu. Inference hợp lệ cho panel còn cần nghiên cứu riêng.

\section{Experimental protocol}
Hai seed 20261225, 20261226; primary có ba outer province folds và inner grouped 3-fold CV. Một tỉnh chỉ ở một test fold trong mỗi seed; không random row splits. Selection, eligibility, median, scaling và nuisance fit đều training-only. Đây là retrospective cross-province evaluation; không tự là real-time forecasting. Sáu experiments giữ cùng observations, folds, seeds và reference residuals trong mỗi scenario.
\begin{equation}L_R=\frac1n\sum_{j=1}^n\bigl(u_j^{\mathrm{ref}}-\widehat\tau_j^{\mathrm{test}}v_j^{\mathrm{ref}}\bigr)^2.\end{equation}
Reference lấy từ Full của cùng scenario. Đối chiếu Phase 1/2 còn tính lại cả hai bộ OOF slopes trên \emph{cùng Phase 2 reference residuals}; không tuyên bố tốt lên từ việc so sánh raw losses với references khác nhau.

Paired analysis tính difference từng observation, trung bình hai seed trước, sau đó resample 63 cụm tỉnh 2.000 lần, dùng cùng cluster draws cho hai procedures. Đây là conditional uncertainty trên fixed OOF predictions, không bao phủ re-estimation selection/nuisances/forest, nor common/spatial dependence.

\noindent\textbf{Giải thích.} Quy tắc trade-off provisional xét relative R-loss tolerance 1\%, 2\%, 5\%, mức giảm chiều ít nhất 30\%, protected-core coverage và giữ Full làm alternative. Primary rule 2\% ở \emph{cả hai} downstream models ưu tiên bộ gọn nhất; không nhìn dấu effect/p-value. Đây không phải formal non-inferiority, không có mentor-approved margin hoặc untouched confirmatory sample.

\noindent\textbf{Lưu ý.} Hai seed là hai partitions của cùng dữ liệu, không phải hai samples độc lập. Temporal sensitivity không là external validation. Nếu review specification thay đổi sau khi xem sensitivity, cần dữ liệu mới cho xác nhận độc lập.

\noindent\textbf{Công việc tiếp theo.} Paired analysis, outer metrics và sensitivities đã chạy. Cần mentor xác nhận tolerance, mục tiêu generalization và interpretation trước quyết định chính thức.

\section{Kết quả thực nghiệm}
@@PRIMARY@@
@@NUISANCE@@
\begin{figure}[htbp]\centering\includegraphics[width=.94\linewidth]{figures/r_loss_phase2.png}\caption{R-loss Phase 2 trên cùng sample và reference residuals; thấp hơn tốt hơn về residual fit, không đo causal error thật.}\end{figure}
@@EFFECTS@@
@@COMMON@@
\noindent\textbf{Giải thích.} Mean $p$ là số inputs trung bình ở training folds, khác final full-sample refit. RMSE/MAE thể hiện nuisance prediction; không trực tiếp đo hiệu quả chính sách. Ở Phase 2, R-loss DML nhỏ nhất thuộc @@PRIMARY_WINNER@@, CF nhỏ nhất thuộc @@CF_WINNER@@. Các comparisons và CI được giữ đầy đủ, không chỉ chọn configuration thuận lợi.

\noindent\textbf{Lưu ý.} Slope ở các adjustment universes có thể nhắm những projections khác nhau, dù exposure/outcome và đơn vị giữ nguyên. Không đối chiếu PLR và mean CF như cùng estimand, và không chọn features theo statistical significance.

\noindent\textbf{Công việc tiếp theo.} Seed/fold metrics đã xuất. Interpretation causal và adoption policy vẫn cần domain review; không diễn giải kết quả kỹ thuật như tác động đã xác nhận.

\section{So sánh bộ đặc trưng}
@@COUNTS@@
@@PAIRED@@
\[\operatorname{Reduction}(S)=1-\frac{|S|}{|S_{\mathrm{Full}}|},\qquad \Delta R=R_S-R_{\mathrm{Full}},\qquad \operatorname{Relative}=100\frac{\Delta R}{R_{\mathrm{Full}}}.\]
Loss difference dương nghĩa là residual fit kém hơn Full; khoảng conditional bootstrap giao 0 chưa chứng minh tương đương. Pure stability bảng trên loại ảnh hưởng forced insertion; outcome/treatment/union đều được báo riêng, cùng frequency của từng feature và fold-specific lists.

\subsection*{Sensitivity đã thực hiện}
@@SENSITIVITY@@
@@SENS_FINDINGS@@
Loại preliminary outcomes giữ 384 observations; bỏ tám discrepancies giữ 496. Flagged-break sensitivity dùng flags treatment/outcome trong source CSV, không gọi đây là nguyên nhân revision đã xác minh. Missingness 40/80\% đánh giá quy tắc eligibility, không thay grid alpha hoặc learner settings. Temporal holdout dùng training đến $t=2020$, embargo 2021, test 2022--2023; các nuisance, selection và forest không nhìn test outcomes. Mỗi scenario chạy cả Full/Lasso/EN, không test lại một frozen list chọn từ 504 dòng rồi tự gọi độc lập.

\subsection*{Điều tra calibration}
Giữ diagnostic gốc:
\begin{equation}u_j^{\mathrm{ref}}=a v_j^{\mathrm{ref}}+b v_j^{\mathrm{ref}}(\widehat\tau_j-\overline{\widehat\tau})+e_j.\end{equation}
Kiểm tra độc lập bằng WLS của $u/v$ lên $1,\widehat\tau-\bar{\widehat\tau}$, weights $v^2$, cho cùng coefficients trong numerical tolerance. Regression thêm within-fold centering, fold indicators và fold-by-residual terms là diagnostic xem variation giữa partitions, không là model thay thế hoặc tuning forest.
@@CALIBRATION@@
@@CAL_FINDINGS@@

\noindent\textbf{Giải thích.} Nếu global và within-fold calibration khác nhau, một phần tín hiệu có thể gắn với partition-level slope offsets. Nếu vẫn bất lợi, không có lý do ép calibration dương. Clustered SE ở đây chưa bao phủ full generated-prediction uncertainty hoặc common shocks. Các giá trị và signs thực tế phải đọc từ bảng, không phải kỳ vọng lý thuyết.

\noindent\textbf{Lưu ý.} Không so sánh absolute losses giữa subsets khác nhau như một treatment improvement. Overlap diagnostics theo tỉnh/năm là residual variation/support, không chứng minh conditional positivity hoàn chỉnh.

\noindent\textbf{Công việc tiếp theo.} Priority 1 sensitivity đã chạy trong phạm vi flags và dữ liệu; richer history, verified revision causes và alternative panel-aware specification còn cần thực hiện nếu nghiên cứu tiếp. Không fine-tune downstream nhằm cải thiện calibration.

\section{Bộ biến đề xuất}
Theo frozen provisional rule, bộ bàn giao ưu tiên \textbf{@@CHOSEN@@}, có \textbf{@@NSELECTED@@ inputs}. Các alternatives được giữ đầy đủ: Full @@NFULL@@, Lasso @@NLASSO@@, Elastic Net @@NEN@@. Đây là kết quả của selection/refit hiện tại và quy tắc trade-off, không mặc định Elastic Net luôn thắng. Mentor chưa phê duyệt causal core hay tolerance, nên chưa có một adjustment set được xác nhận duy nhất.

Ưu tiên ở đây chỉ là compact procedure trên primary retrospective evaluation. Temporal CF sensitivity vượt primary tolerance, nên chuyển giao Full và Elastic Net cùng Lasso như các alternatives; chưa có một bộ duy nhất được xác minh tốt nhất trên mọi mục tiêu generalization.

Danh sách economic inputs của bộ refit đề xuất (12 design dummies vùng/năm được lưu trong manifest riêng):
\begin{itemize}@@SELECTED@@\end{itemize}
Full/Lasso/EN đều có file before-imputation và exploratory-refit. \path{engineered_dataset.csv} là alias của bộ refit ưu tiên; \path{engineered_dataset_before_imputation.csv} dùng để đánh giá lại với training-only preprocessing. Median toàn mẫu chỉ dùng refit thăm dò. Preprocessing configuration, feature lists, protected core, transformations và version Phase 2 được đóng băng.

\noindent\textbf{Giải thích.} Bằng chứng evaluation nhắm \emph{procedure chọn biến theo folds}, không nhắm frozen list được chọn bằng toàn bộ 504 labels. Việc danh sách final khác Mean $p$ là bình thường vì sample training thay đổi. Mọi bộ giữ các features được bảo vệ dù Regularization trả coefficient 0.

\noindent\textbf{Lưu ý.} Compactness và mean loss thresholds không thay được causal admissibility. Full luôn là alternative; những sensitivity bất lợi và uncertainty được giữ, không tối ưu chọn feature theo từng sample sau khi nhìn kết quả.

\noindent\textbf{Công việc tiếp theo.} Handoff engineering đã hoàn thành; human confirmation cần thiết trước frozen confirmatory specification. Nếu mentor chưa chốt, chuyển giao cả ba procedures và trade-offs thay vì quảng bá một bộ tối ưu nhân quả.

\section{Diễn giải kinh tế}
Mọi candidate đã có review định nghĩa, timing, transformation, role, decision và evidence boundary, không chỉ các biến final. Trong 14 UNEXPLAINED cũ, các cơ chế hợp lý được chuyển sang PLAUSIBLE; những biến chưa có cơ sở tiếp tục để trống cơ chế, không buộc hoàn thiện hình thức. Bảng dưới dùng tên không lặp tiền tố \texttt{lag\_\_}:
\begin{longtable}{@{}p{.36\linewidth}p{.13\linewidth}p{.23\linewidth}p{.20\linewidth}@{}}
\caption{Rà soát 14 biến UNEXPLAINED Phase 1. Status không tự là causal approval.}\\
\toprule Feature & Unit nguồn & Economic status & Decision \\\midrule\endhead
@@REVIEW14@@
\bottomrule\end{longtable}

Literacy đo dân số từ 15 tuổi biết chữ, không thay trained labor. FDI projects là dự án được cấp phép, không là vốn thực hiện. Firm profit là lợi nhuận trước thuế, có thể âm; housing là diện tích nhà hoàn thành trong năm, không là stock; freight là nghìn tấn vận chuyển địa phương, không là tấn-km; deflator GRDP không là CPI; vaccination là tỷ lệ trẻ dưới một tuổi được tiêm đủ. Các khác biệt định nghĩa này ảnh hưởng causal role và transformation interpretation.

Bộ refit ưu tiên còn @@NUNEXPLAINED@@ economic inputs mang UNEXPLAINED: @@UNEXPLAINED@@. Danh sách toàn bộ candidates chưa giải thích, bao gồm quarantine, được lưu riêng. PLAUSIBLE chỉ là hypothesis; SUPPORTED không được gán vì coefficient khác 0. Mỗi selected hoặc rejected feature giữ statistical evidence, penalty status và lý do, không coi zero coefficient đồng nghĩa vô nghĩa kinh tế.

\noindent\textbf{Giải thích.} Protected growth/development/fiscal/structure/history variables được giữ vì adjustment assumptions, không nhờ lựa chọn dự báo. Các proxy khác có thể hữu ích cho prediction nhưng không được tự nâng thành confounder. Nguồn Việt Nam hỗ trợ broad context, catalog hỗ trợ meaning/units; không có bằng chứng kinh tế đủ mạnh cho mọi edge.

\noindent\textbf{Lưu ý.} Cơ chế cho $D$ và $Y$ phải phân biệt; một prognostic variable không nhất thiết gây treatment. UNEXPLAINED có thể còn trong một exploratory set nếu timing hợp lệ, nhưng causal review status phải hiển thị.

\noindent\textbf{Công việc tiếp theo.} Review engineering mọi candidate và 14 biến đã thực hiện. Các hypotheses/roles chưa được mentor kiểm chứng cần tiếp tục human review; không bịa nguồn để tăng tỷ lệ ``giải thích được''.

\section{Final DAG và adjustment discussion}
Final high-level DAG giữ causal edges hợp lý của initial graph; thêm detailed graph cho mười protected economic variables và mapping cho mọi candidate, kể cả nodes không kết nối. Chỉ các edges có cơ chế giả định rõ được vẽ; không ép các biến yếu, proxy hoặc quarantine vào một causal relationship chưa có căn cứ. Edges lưu source/destination, mechanism, timing, evidence status và remaining assumptions; kiểm tra không có directed cycles.
\begin{figure}[htbp]\centering\includegraphics[width=.96\linewidth]{dag/final_dag.png}\caption{Final high-level DAG. Annotation selection tách khỏi causal assumptions; edges không thay đổi theo coefficients.}\end{figure}
\begin{figure}[htbp]\centering\includegraphics[width=\linewidth]{dag/detailed_dag.png}\caption{Detailed proposed DAG theo protected economic variables, chia hai panel để đọc rõ. Mọi cạnh nét đứt là hypothesis chưa xác minh, không phải kết quả causal discovery.}\end{figure}

\noindent\textbf{Giải thích.} Adjustment specification dự kiến chặn $D\leftarrow$ development/structure/fiscal context $\rightarrow Y$ và history paths nếu roles đúng; $U\rightarrow D,U\rightarrow Y$ vẫn có thể còn mở. Không condition on post-treatment mediator; hypothetical selection/reporting colliders không được dùng như controls quan sát. Moderator là annotation ngoài causal effect node, không vẽ một node giả gọi ``treatment effect''.

\noindent\textbf{Lưu ý.} Acyclic chỉ xác nhận hình thức DAG. Group-level hoặc variable-level graph không tự chứng minh identification. Mandatory assumed core vẫn cần human confirmation; chưa có một backdoor-complete adjustment set được xác minh.

\noindent\textbf{Công việc tiếp theo.} Graphs, editable DOT, nodes/edges, mappings và adjustment spec đã xuất. Mentor cần duyệt kinh tế và causal assumptions; không cập nhật cạnh theo feature importance hoặc correlation.

\section{Hạn chế và điểm cần xác nhận}
\begin{itemize}
\item Intervention tỷ trọng chưa duy nhất; state-sector investment không đồng nhất chi ngân sách. Official growth definition được kiểm tra kỹ thuật nhưng estimand cần xác nhận.
\item Lag một năm không giải quyết anticipated growth, treatment history, unobserved province factors hoặc spillovers. Protected core là assumption-based, không phải confounders đã xác minh.
\item Region/year không thay province FE. Province-cluster DML SE và diagnostic SE chưa xử lý common/spatial dependence. CF CI vẫn NA; heterogeneity chưa dùng để xếp hạng chính sách.
\item Primary chỉ 504 dòng, 63 cụm; subsets còn nhỏ hơn. Missing, series breaks, preliminary/revised data và lack of vintage hạn chế interpretation. Không có true causal effect để đánh giá chính xác causal error.
\item Conditional bootstrap giữ cố định toàn bộ OOF fits; không bao phủ selection/nuisance/forest re-estimation. Tolerance là provisional, không có formal non-inferiority design.
\item Internal temporal sensitivity đã chạy nhưng không tạo external independent validation. Long-format screen không đồng nghĩa review causal mọi chỉ tiêu. Richer history và alternative panel-aware model chưa thực hiện.
\item Numerical pipeline tái lập không là chứng nhận nhận dạng hoặc mentor approval; adaptation không có methodological novelty và không reproduction số liệu paper gốc.
\end{itemize}

\subsection*{Các công việc cần làm để hoàn thiện Feature Engineering}
Trạng thái dưới đây dựa trên implementation đã chạy và artifacts đã xuất, không phải kế hoạch cũ được chép lại. COMPLETED chỉ áp dụng phần engineering/analysis cụ thể; không đánh dấu causal approval là hoàn tất.
@@STATUS@@

\noindent\textbf{Giải thích.} Các engineering tasks đã hoàn thành bao gồm audit, timing/preprocessing checks, regularization hai tasks, six configurations, pure stability, paired comparisons, planned sensitivities, handoff ba sets, DAG source và report rendering. Các việc còn lại chủ yếu là nguồn vintage/revision, causal/economic review hoặc Priority 2 mở rộng.

\noindent\textbf{Lưu ý.} Tiêu chí chuyển giao kỹ thuật đã được đáp ứng khi artifacts và kiểm tra có thật; tiêu chí ``treatment/outcome và causal roles được nhóm duyệt'' vẫn REQUIRES HUMAN CONFIRMATION. Không dùng việc hoàn tất code để thay quyết định khoa học của mentor.

\noindent\textbf{Công việc tiếp theo.} PENDING: richer lag history, panel-aware alternative, dữ liệu mới/untouched confirmatory evaluation, fully panel-valid CF inference. REQUIRES HUMAN CONFIRMATION: intervention, protected core/roles, causal edges, tolerance và lựa chọn chính thức. PARTIALLY COMPLETED: publication vintage/revision causes và substantive review các long indicators ngoài shortlist.

\section{Tài liệu tham khảo}
\begingroup\small
\renewcommand{\section}[2]{}
\begin{thebibliography}{9}
\bibitem{ahrens} Ahrens, A., Chernozhukov, V., Hansen, C., Kozbur, D., Schaffer, M., Wiemann, T. \emph{An Introduction to Double/Debiased Machine Learning}. Local arXiv:2504.08324v2, 12/02/2026; manuscript 16/02/2026. \url{https://arxiv.org/abs/2504.08324v2}.
\bibitem{tang} Tang, W., Zhou, Q. (2025). \emph{Can green financial policy drive urban carbon unlocking efficiency? A causal inference approach based on double machine learning}. Frontiers in Environmental Science 13, 1608475. \url{https://doi.org/10.3389/fenvs.2025.1608475}.
\bibitem{stetter} Stetter, C., Mennig, P., Sauer, J. (2022). \emph{Using Machine Learning to Identify Heterogeneous Impacts of Agri-Environment Schemes in the EU}. ERAE 49(4), 723--759. \url{https://doi.org/10.1093/erae/jbab057}. Bản tác giả trong luận án TUM, Chương 5, không giả nhận đã đọc bản typeset sau paywall.
\bibitem{rehill} Rehill, P. \emph{How do applied researchers use the Causal Forest? A methodological review}. \url{https://arxiv.org/html/2404.13356v2}.
\bibitem{econml} EconML 0.16.0, \texttt{econml.grf.CausalForest}, official API và local moments. \url{https://www.pywhy.org/EconML/_autosummary/econml.grf.CausalForest.html}.
\bibitem{gso} GSO, ba ấn phẩm tỉnh 2015--2024, catalog và correction log được cung cấp. Nguồn bổ sung: Công báo, Thông tư 20/2024/TT-BKHĐT, metadata/official reporting attachments. \url{https://congbao.chinhphu.vn/van-ban/thong-tu-so-20-2024-tt-bkhdt-43261/52907.htm}. Không dùng regime hiệu lực 2025 để khẳng định vintage lịch sử.
\bibitem{wb2035} World Bank và Bộ Kế hoạch và Đầu tư (2016), \emph{Vietnam 2035: Toward Prosperity, Creativity, Equity, and Democracy}, overview đã đọc, PDF pp.25,32,67--70 (publication pagination khác PDF index). \url{https://documents1.worldbank.org/curated/en/936571467996735625/pdf/103435-PUB-PUBLIC-VN2035-English-Final.pdf}.
\bibitem{wb2045} World Bank (2025), \emph{Viet Nam 2045---Breaking Through: Institutions for a High-Income Future}, official publication page, public investment/provincial institutions discussion. \url{https://www.worldbank.org/en/country/vietnam/publication/viet-nam-2045-breaking-through-institutions-for-a-high-income-future}.
\end{thebibliography}\endgroup

\noindent Nguồn thực nghiệm: outputs Phase 2 cùng execution logs, source SHA-256 và frozen configs. Báo cáo v1 được giữ nguyên để đối chiếu format/nội dung; mọi số mới trong bảng lấy từ kết quả đã chạy, không sao chép hoặc tự dựng kết quả.
\end{document}
'''
