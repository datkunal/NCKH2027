"""Vietnamese research report, embedded figures and UTF-8 PDF with real run results."""
import json
import re
import html
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,PageBreak
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

REFS = '''- Ahrens, A., Chernozhukov, V., Hansen, C., Kozbur, D., Schaffer, M., & Wiemann, T. *An Introduction to Double/Debiased Machine Learning*. Bản PDF local arXiv:2504.08324v2, 12/02/2026, ngày bản thảo 16/02/2026. https://arxiv.org/abs/2504.08324v2
- Tang, W., & Zhou, Q. (2025). *Can green financial policy drive urban carbon unlocking efficiency? A causal inference approach based on double machine learning*. Frontiers in Environmental Science 13, 1608475. https://doi.org/10.3389/fenvs.2025.1608475
- Stetter, C., Mennig, P., & Sauer, J. (2022). *Using Machine Learning to Identify Heterogeneous Impacts of Agri-Environment Schemes in the EU: A Case Study*. European Review of Agricultural Economics 49(4), 723–759. https://doi.org/10.1093/erae/jbab057 . Đã đọc bản tác giả trong luận án TUM, Chương 5, §5.3–5.4, PDF tr.151–156; không giả nhận đã truy cập bản typeset sau paywall.
- Rehill, P. *How do applied researchers use the Causal Forest? A methodological review*. arXiv:2404.13356v2. https://arxiv.org/html/2404.13356v2 ; §4.2, §5.1–5.3.
- EconML 0.16.0, `econml.grf.CausalForest`, API và phương trình local moments: https://www.pywhy.org/EconML/_autosummary/econml.grf.CausalForest.html
- GSO, ba ấn phẩm dữ liệu tỉnh 2015–2024; danh mục `indicators.csv`, code tạo dữ liệu gốc và nhật ký `corrections.csv`. Đơn vị hành chính lịch sử 63 tỉnh, không ánh xạ sang địa giới mới.
'''

def figures(out,aligned,comparison,kept):
    figdir=out/'figures';figdir.mkdir(exist_ok=True)
    colorset={'full':'#2563eb','lasso':'#d97706','elastic_net':'#059669'}
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    fig,axes=plt.subplots(1,2,figsize=(10,3.8))
    for ax,model in zip(axes,['DML','Causal Forest']):
        sub=comparison[comparison.model.eq(model)]
        ax.bar(sub.feature_set,sub.mean_reference_r_loss,color=[colorset[x] for x in sub.feature_set])
        ax.set_title(model);ax.set_ylabel('Held-out R-loss (shared residuals)');ax.tick_params(axis='x',rotation=15)
    fig.suptitle('Same observations, folds, seeds and reference nuisance residuals')
    fig.tight_layout();fig.savefig(figdir/'r_loss_comparison.png',dpi=180);plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(10,3.8))
    axes[0].hist(aligned.treatment,bins=20,color='#2563eb',edgecolor='white')
    axes[0].set_xlabel('State investment / total investment (%)');axes[0].set_ylabel('Province-year observations')
    axes[1].scatter(aligned.outcome_from_levels,aligned.outcome,s=10,alpha=.55,color='#059669')
    axes[1].plot([-30,80],[-30,80],color='gray',ls='--',lw=1)
    axes[1].set_xlabel('Growth from real GRDP levels (%)');axes[1].set_ylabel('Official real growth index - 100 (%)')
    fig.tight_layout();fig.savefig(figdir/'data_diagnostics.png',dpi=180);plt.close(fig)
    oof=pd.read_csv(out/'oof_predictions.csv')
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    for method in ['full','lasso','elastic_net']:
        a=oof[(oof.seed==oof.seed.min())&oof.feature_set.eq(method)]
        axes[0].hist(a.cf_partial_slope,bins=20,alpha=.4,label=method,color=colorset[method])
    axes[0].set_xlabel('Held-out conditional partial slope per 1pp D');axes[0].set_ylabel('Observations');axes[0].legend(fontsize=8)
    top=kept[~kept.mandatory_control].sort_values('selection_frequency',ascending=False).head(15).iloc[::-1]
    axes[1].barh(top.feature_name.str.replace('lag__',''),top.selection_frequency,color='#059669')
    axes[1].set_xlim(0,1.05);axes[1].set_xlabel('EN union frequency across 6 outer fits')
    axes[0].set_title('Dispersion is not proof of causal heterogeneity')
    fig.tight_layout();fig.savefig(figdir/'heterogeneity_selection.png',dpi=180);plt.close(fig)

def markdown_pdf(md,outfile):
    """Small deterministic Markdown renderer: retains prose/tables/figures, wraps cells."""
    font='/usr/share/fonts/truetype/dejavu/'
    pdfmetrics.registerFont(TTFont('DV',font+'DejaVuSans.ttf'))
    pdfmetrics.registerFont(TTFont('DV-Bold',font+'DejaVuSans-Bold.ttf'))
    pdfmetrics.registerFontFamily('DV',normal='DV',bold='DV-Bold',italic='DV',boldItalic='DV-Bold')
    styles=getSampleStyleSheet()
    for key in ['Normal','Heading1','Heading2','Heading3','Title']:
        styles[key].fontName='DV';styles[key].leading=styles[key].fontSize*1.4
    styles['Normal'].fontSize=9;styles['Normal'].leading=13
    styles['Heading1'].fontSize=15;styles['Heading1'].spaceBefore=14
    styles['Heading2'].fontSize=12;styles['Heading2'].spaceBefore=10
    styles.add(ParagraphStyle('SmallCell',fontName='DV',fontSize=6.7,leading=9))
    story=[]
    lines=md.splitlines();i=0
    def para(text,style='Normal'):
        text=html.escape(text)
        text=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',text)
        return Paragraph(text,styles[style])
    while i<len(lines):
        line=lines[i].strip()
        if not line:
            if not (story and isinstance(story[-1],Paragraph) and story[-1].style.name in ['Title','Heading1','Heading2']):story.append(Spacer(1,5))
            i+=1;continue
        if line.startswith('!['):
            match=re.search(r'\]\(([^)]+)\)',line)
            path=outfile.parent/match.group(1) if match else None
            if path and path.is_file():
                from PIL import Image as PILImage
                with PILImage.open(path) as im:w,h=im.size
                width=490;story.append(Image(str(path),width=width,height=width*h/w))
            i+=1;continue
        if line.startswith('|'):
            raw=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                bits=[b.strip() for b in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r'[:\- ]+',b or '-') for b in bits):raw.append(bits)
                i+=1
            ncols=max(len(r) for r in raw)
            cells=[[para(c,'SmallCell') for c in r] for r in raw]
            table=Table(cells,colWidths=[490/ncols]*ncols,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEABOVE',(0,0),(-1,0),.8,colors.black),('LINEBELOW',(0,0),(-1,0),.5,colors.black),('LINEBELOW',(0,-1),(-1,-1),.8,colors.black),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
            story.append(table);continue
        if line.startswith('#'):
            depth=len(line)-len(line.lstrip('#'))
            story.append(para(line.lstrip('# ').strip(),'Title' if depth==1 else ('Heading1' if depth==2 else 'Heading2')))
        elif line.startswith('```'):
            i+=1
            while i<len(lines) and not lines[i].startswith('```'):
                story.append(para(lines[i],'Normal'));i+=1
        else:story.append(para(line))
        i+=1
    def footer(canvas,doc):
        canvas.setFont('DV',8);canvas.drawString(45,25,'NCKH2027 | Exploratory regularization evaluation');canvas.drawRightString(550,25,str(doc.page))
    SimpleDocTemplate(str(outfile),pagesize=A4,rightMargin=45,leftMargin=45,topMargin=40,bottomMargin=45,title='Regularization-based Feature Engineering',author='NCKH2027 reproducible pipeline').build(story,onFirstPage=footer,onLaterPages=footer)

def build_reports(root,out,aligned,X,audit,cfg,comparison,fe,kept):
    figures(out,aligned,comparison,kept)
    compact=comparison[['experiment','model','feature_set','mean_outer_n_features','mean_outcome_rmse','mean_treatment_rmse','mean_reference_r_loss']].copy()
    compact.columns=['Exp','Model','Features','Mean p','RMSE Y','RMSE D','R-loss']
    effects=comparison[['experiment','estimate_primary_seed','standard_error_primary_seed','ci_low_primary_seed','ci_high_primary_seed','estimate_second_seed']].copy()
    effects.columns=['Exp','Slope seed 1','SE','CI low','CI high','Slope seed 2']
    effect_table=effects.copy()
    for column in effect_table.columns[1:]:effect_table[column]=effect_table[column].map(lambda value:'NA' if pd.isna(value) else f'{value:.4f}')
    feature_table=fe[['feature_set','final_refit_n_features','feature_reduction_ratio','pairwise_jaccard_union_stability']].rename(columns={'feature_set':'Features','final_refit_n_features':'p final','feature_reduction_ratio':'Reduction','pairwise_jaccard_union_stability':'Jaccard'})
    recommended=list(kept.feature_name)
    unexplained=kept[kept.economic_reasoning_status.eq('UNEXPLAINED')].feature_name.tolist()
    hp=pd.read_csv(out/'hyperparameters.csv')
    boundary=int(hp.alpha_boundary.sum())
    solver_warnings=int(hp.get('cv_solver_warning_count',pd.Series([0])).sum())
    full_dml=comparison.loc[comparison.experiment.eq('E1')].iloc[0]
    en_dml=comparison.loc[comparison.experiment.eq('E3')].iloc[0]
    full_cf=comparison.loc[comparison.experiment.eq('E4')].iloc[0]
    en_cf=comparison.loc[comparison.experiment.eq('E6')].iloc[0]
    cf_raw=pd.read_csv(out/'causal_forest_results.csv')
    report=f'''# Regularization-based Feature Engineering và đánh giá nhân quả thăm dò

Ngày thực hiện: 25/12/2026. Nhánh regularization. Dữ liệu thực; không sinh dữ liệu giả. Trạng thái: đã thực thi sáu experiments, diễn giải nhân quả còn phụ thuộc các giả định chưa xác minh.

## 1. Bài toán và mục tiêu

Đánh giá sự liên quan đã điều chỉnh của tỷ trọng vốn đầu tư thực hiện khu vực Nhà nước tại tỉnh i năm t với tăng trưởng GRDP thực tổng thể năm t+1. Đơn vị duy nhất là tỉnh–năm. Không chia dữ liệu hay ước lượng theo ngành. Regularization là bước chuẩn bị đặc trưng; DML và Causal Forest là downstream baselines cố định.

## 2. Đặc điểm và chất lượng dữ liệu

Bản sao panel có {audit['raw_rows']} dòng, {audit['raw_columns']} cột, {audit['provinces']} tỉnh, 2015–2024; balanced panel, {audit['duplicates']} dòng trùng khóa. Có 87 biến kinh tế trong panel. Long-format có 1.458 chỉ tiêu danh mục nhưng pipeline không tự động kéo toàn bộ vào candidate set khi chưa review định nghĩa. Bộ candidate gồm {X.shape[1]} cột sau transformations, sáu tỷ số và 12 design controls.

Audit lưu missingness, unique/near-constant fraction, {audit['high_correlation_pairs']} cặp tương quan tuyệt đối ít nhất 0,95, cờ series breaks và sơ bộ. Correlation chỉ là audit, không dùng để suy luận causal edges hoặc xóa hàng loạt biến. Thu nhập/nghèo thiếu khoảng nửa số năm; imputation không phục hồi thông tin bị thiếu. Có {audit['preliminary_outcomes']} outcome sơ bộ trong mẫu; dữ liệu là vintage hồi tố, không phải dữ liệu có sẵn theo thời gian thực.

## 3. Treatment và outcome

Treatment: D(i,t) = 100 × invest_state(i,t) / invest_total(i,t). Tử số CT0376, mẫu số CT0375 đều là vốn đầu tư thực hiện, giá hiện hành, tỷ đồng. D ở đơn vị điểm phần trăm tỷ trọng, không phải mức đầu tư công ngân sách. Khu vực Nhà nước rộng hơn riêng chi ngân sách; tăng tỷ trọng có thể do tử số tăng hoặc mẫu số/đầu tư tư nhân giảm. Chưa có intervention mapping chính thức phân biệt các cơ chế này: cần người nghiên cứu xác nhận.

Outcome chính: Y(i,t+1) = grdp_growth_index(i,t+1) − 100, chỉ số CT0064 theo giá so sánh 2010. Chọn tăng trưởng tổng thể, không dùng GRDP/người làm outcome. Nguồn dự án cũ có nội dung multi-outcome không còn thuộc phạm vi nhiệm vụ này. Lựa chọn chỉ tiêu chính thức là quyết định adaptation được công bố, cần xác nhận cuối cùng về estimand.

Công thức audit: Y_levels(i,t+1) = 100 × [GRDP_real(i,t+1)/GRDP_real(i,t) − 1]. Có {audit['outcome_disagreement_gt_5pp']} quan sát lệch trên 5 điểm phần trăm; chênh lệch tuyệt đối lớn nhất {audit['outcome_max_disagreement']:.2f}. Không thay outcome chính bằng tỷ số mức qua các series breaks. Công thức audit không phải robustness causal experiment riêng.

## 4. Temporal alignment

Ghép exact keys (province_id,t−1), (province_id,t), (province_id,t+1), không dùng positional shift mặc định. Loại 63 quan sát t=2015 thiếu covariates 2014 và 63 quan sát t=2024 chưa có outcome 2025. Mẫu chung: {audit['aligned_rows']} quan sát, t=2016–2023, outcome 2017–2024. Tất cả covariates kinh tế là t−1; không có biến t+1, tử số/mẫu số treatment cùng năm t, hay GRDP t làm controls. Các số liệu t−1 có thể đã được sửa hồi tố, nên temporal validity theo economic reference year chưa bảo đảm availability theo publication vintage.

## 5. Cơ sở phương pháp

Tang & Zhou §4.1, §5.1 cung cấp bối cảnh Lasso-CV/Elastic Net-CV kết hợp DML; adaptation ở đây dùng continuous regression treatment thay chính sách nhị phân. Không sao chép interpolation toàn panel, kết quả causal hay mức ý nghĩa từ paper.

Ahrens et al., local v2, §2.1 Example 2 và §2.3: sử dụng PLR partialling-out và orthogonal score. DML không tự khắc phục unobserved confounding; Neyman orthogonality chỉ giảm độ nhạy bậc nhất với nuisance error dưới assumptions tương ứng.

Stetter et al., bản tác giả §5.4.3, dùng contextual predictors theo cơ chế và thông tin trước treatment; ở đây thích nghi bằng lag một năm. Rehill §4.2 và §5.1 lưu ý nhận dạng và diễn giải heterogeneity. Không coi dự báo tốt là chứng minh causal identification.

## 6. Initial DAG và giả định

Initial DAG đã được xuất trước Regularization. Các đường D ← X(t−1) → Y và D ← H(t−1) → Y là giả thuyết cần adjustment; U không quan sát có thể để backdoor mở. Region/year là design controls bắt buộc, chưa có danh sách mandatory economic confounders được xác nhận. Giả định chưa chứng minh gồm conditional exchangeability, positivity và no interference. Moderators được lưu riêng; mediator sau treatment không đưa vào controls.

![Initial DAG](dag/initial_dag.png)

## 7. Preprocessing

Biến mức không âm dùng log1p trong đơn vị gốc; firm_profit và fdi_registered_usd dùng signed-log để giữ giá trị âm. Các rate/index giữ nguyên; thêm tỷ trọng ba ngành GRDP, hai nhóm lao động và tỷ trọng vốn Nhà nước quá khứ. Bỏ tỷ trọng lao động dịch vụ khỏi phần tỷ số bổ sung để tránh đẳng thức tổng ba tỷ trọng; vẫn giữ mức việc làm ngành. Biến tổng và thành phần tương quan mạnh vẫn có thể giữ, vì chúng có ý nghĩa kinh tế khác nhau và Elastic Net xử lý nhóm tương quan.

Trong mỗi training fold, loại feature có trên 60% missing hoặc chỉ một giá trị phân biệt; design controls vẫn giữ. Missing còn lại dùng median training. X và target được standardize khi chọn Regularization. RF/GRF dùng inputs đã impute nhưng không scale. Không interpolation qua năm tương lai, không PCA hoặc latent representation. Toàn bộ công thức, nguồn, đơn vị và thời điểm nằm trong transformation_ledger.csv.

## 8. Regularization-based selection

Tối thiểu hóa trên training standardized data:

Objective = (1/(2n)) Σ(z_y − b₀ − Zb)² + α [ρ ||b||₁ + (1−ρ)/2 ||b||₂²].

Lasso đặt ρ=1; Elastic Net xét ρ ∈ {{0,2; 0,5; 0,8}}. Grid α gồm chín giá trị 1 đến 0,002. Inner grouped 3-fold CV chọn MSE nhỏ nhất, riêng cho l(X)=E[Y|X] và m(X)=E[D|X]. Threshold hệ số chuẩn hóa khác 0 là 10⁻⁶. Hợp outcome-selected và treatment-selected với design controls là quyết định engineering, không đề xuất phương pháp mới. Thêm năm moderators prespecified cho cả Lasso và Elastic Net để không phụ thuộc hoàn toàn vào prediction selection.

Lưu coefficient chuẩn hóa và hệ số theo đơn vị input, α, ρ, selection frequencies theo sáu outer fits, OOF RMSE/MAE, Jaccard stability. {boundary}/{len(hp)} nuisance fits chạm biên grid α; đây là hạn chế tuning hữu hạn được lưu, không mở rộng grid sau khi xem evaluation winner.

Solver tối đa {cfg['solver_max_iter']} iterations, tolerance {cfg['solver_tolerance']}. Một tổ hợp α/ρ không hội tụ trong bất kỳ inner fold nào bị đánh dấu không hợp lệ cho CV, không được chọn dựa trên loss chưa đáng tin cậy. Lưu toàn bộ dual gaps/iterations và convergence flags trong regularization_cv_solver_diagnostics.csv; ghi nhận {solver_warnings} cảnh báo ở các alpha paths của outer-training selection. Các final fits được chọn phải hội tụ; cảnh báo ở candidate paths không bị che thành kết quả hội tụ thành công.

## 9. Baseline DML

Learner cố định RandomForestRegressor: 120 cây, min leaf=10, max depth=6; cùng quy tắc cho cả hai nuisance tasks và cả ba bộ biến. Với OOF predictions:

u_j = Y_j − l_hat[-fold](X_j); v_j = D_j − m_hat[-fold](X_j).

θ_hat = Σ(v_j u_j) / Σ(v_j²); ψ_j(θ) = v_j(u_j − θ v_j).

Province-cluster sandwich: SE² = [G/(G−1)] × Σ_g [Σ_(j in g) ψ_j]² / [Σ_j v_j²]², G=63. CI dùng t_(62). Không có province FE, chỉ region/calendar controls. Common shocks/spatial dependence ngoài cụm chưa giải quyết; vì vậy suy luận vẫn thăm dò. PLR slope có thể là residual-variance-weighted average dưới heterogeneous effects, không tự đồng nhất với mean forest slope hay average derivative tổng quát.

## 10. Baseline Causal Forest

Dùng implementation sẵn EconML 0.16.0 grf.CausalForest; môi trường không có R. Forest 400 cây, honest=True, min leaf=12, depth=5, max_features=sqrt, max_samples=0,45, min_var_fraction_leaf=0,01, inference=False, fit_intercept=False. Ước lượng local moment E[v(u−τ(X)v)|X]=0. Inner OOF residuals trong outer training được tạo bằng selection học lại trên từng inner-training subset. Outer held-out observations không tham gia chọn features, median, standardization, nuisance fit hay forest fit của chính chúng.

Adjustment variables và moderators cùng nằm trong X của implementation, không có tách riêng trong GRF baseline này. Mean τ_hat là sample mean conditional partial slopes, có diễn giải causal marginal effect chỉ dưới điều kiện phù hợp và locally linear response đối với D. Forest SE/CI để NA: honesty/subsampling ở mức dòng chưa hỗ trợ province-cluster inference. Phân tán τ_hat chỉ mô tả heterogeneity dự báo, không tự chứng minh heterogeneity nhân quả.

## 11. Experimental protocol

Hai seed {cfg['seeds']}; mỗi seed 3 outer folds theo tỉnh. Mỗi tỉnh chỉ ở một test fold, không chia ngẫu nhiên theo dòng. Inner grouped 3-fold chọn α/ρ, và cross-fit nuisance training residuals của forest. Mục tiêu đánh giá: tỉnh chưa có trong training trong cùng giai đoạn lịch sử; không phải dự báo tương lai. Không có cam kết temporal out-of-time validation. Dữ liệu các năm sau của tỉnh training có thể xuất hiện trong mô hình đánh giá tỉnh holdout ở năm trước; đây là retrospective cross-province design đã công bố, không phải real-time forecasting.

So sánh E1–E6 giữ cùng quan sát, seed, folds, preprocessing rules và downstream learner settings. R-loss = mean[(u_ref − τ_hat_test v_ref)²], dùng chung reference residuals từ full-features OOF nuisance. DML R-loss dùng θ_train ước lượng hoàn toàn trong outer training, không dùng pooled θ tính trên test labels. Forest calibration là clustered linear diagnostic với regressor v_ref(τ_hat−mean τ_hat), không là kiểm định đầy đủ các assumptions.

## 12. Kết quả thực nghiệm

Metrics dưới đây là trung bình hai seed; cột Mean p là số biến trung bình ở outer training. Final refit p trong file feature_engineering_metrics.csv có thể khác vì handoff dùng toàn bộ mẫu.

{compact.to_markdown(index=False,floatfmt='.4f')}

![R-loss comparison](figures/r_loss_comparison.png)

Tác động theo seed thứ nhất và kiểm tra độ nhạy seed thứ hai, đơn vị điểm phần trăm tăng trưởng trên 1 điểm phần trăm tỷ trọng đầu tư:

{effect_table.to_markdown(index=False,disable_numparse=True)}

NA trong CI forest là không có suy luận hợp lệ theo panel, không phải bằng 0. Hai seed chỉ là đánh giá nhạy cảm với partition, không phải hai mẫu độc lập.

## 13. So sánh bộ đặc trưng

{feature_table.to_markdown(index=False,floatfmt='.4f')}

Trong lần chạy này, Full features có R-loss trung bình thấp nhất ở cả hai downstream models: DML {full_dml.mean_reference_r_loss:.4f} và Causal Forest {full_cf.mean_reference_r_loss:.4f}. Elastic Net lần lượt là {en_dml.mean_reference_r_loss:.4f} và {en_cf.mean_reference_r_loss:.4f}, nên không có bằng chứng downstream rằng bộ giảm chiều vượt Full. Elastic Net giảm RMSE treatment từ {full_dml.mean_treatment_rmse:.4f} xuống {en_dml.mean_treatment_rmse:.4f}, nhưng RMSE outcome tăng từ {full_dml.mean_outcome_rmse:.4f} lên {en_dml.mean_outcome_rmse:.4f}. Lasso có RMSE outcome thấp hơn Full trong trung bình hai seed, dù R-loss không tốt hơn.

Tất cả khoảng tin cậy DML trong hai seed đều bao gồm 0. Không suy ra tác động âm đã được xác nhận chỉ từ dấu point estimate. Calibration slope của forest trong sáu kết quả đều âm (khoảng {cf_raw.calibration_slope.min():.2f} đến {cf_raw.calibration_slope.max():.2f}); diagnostic này không hỗ trợ xếp hạng heterogeneity dự báo, nên không khuyến nghị dùng forest hiện tại để xếp hạng chính sách địa phương.

RMSE/R-loss thấp không chứng minh bộ biến tối ưu nhân quả; không lựa chọn theo dấu, độ lớn effect hay p-value. Alpha grid, giới hạn dữ liệu và thiết kế nuisance có thể chi phối kết quả. Jaccard có thể tăng do design controls/moderators luôn được giữ; stability outcome/treatment selection thuần được báo riêng. Selection-frequency plot dùng union coefficients khác 0, không mặc định forced controls được Lasso/Elastic Net lựa chọn.

## 14. Bộ biến đề xuất

Quy tắc prespecified: Elastic Net union của outcome/treatment selection + 12 design controls + năm moderators. Đề xuất là provisional để review, không khẳng định hơn Full/Lasso về causal quality. Final refit có {len(recommended)} inputs. Handoff full-sample refit không phải bộ biến cố định đã được đánh giá độc lập; đánh giá ở trên áp dụng cho selection procedure theo folds.

{', '.join(recommended)}

engineered_dataset.csv có {len(aligned)} dòng, identifier/treatment/outcome và inputs đã impute theo median final sample; có thể đưa vào forest ngay để refit thăm dò. engineered_dataset_before_imputation.csv phải được dùng nếu đánh giá lại để fit preprocessing trong training. Bản standardized và bản lag economic-scale cùng preprocessing_config.json được bàn giao để truy vết.

## 15. Diễn giải kinh tế

economic_interpretation.md trình bày từng biến giữ lại, definition, transformation, timing, statistical evidence và hypothesis kinh tế khi có. Có {len(unexplained)} biến đề xuất `UNEXPLAINED`: {', '.join(unexplained) if unexplained else 'không có'}. Không điền cơ chế giả để hoàn chỉnh bảng. `PLAUSIBLE` là hypothesis, không phải bằng chứng thực nghiệm Việt Nam. Không diễn giải hệ số nuisance như causal effect và không suy ra biến bị Lasso bỏ là vô nghĩa kinh tế.

![Selection and heterogeneity](figures/heterogeneity_selection.png)

## 16. Final DAG và adjustment discussion

Giữ nguyên causal edges của initial DAG, chỉ bổ sung annotation số biến đề xuất. Có high-level hình PNG/PDF, source DOT chỉnh sửa được, detailed source DOT, bảng nodes/edges và variable-node mapping. Kiểm tra graph không có directed cycles. Việc giữ hay bỏ biến sau selection không xóa causal edge, và đồ thị nhóm không chứng minh identification ở cấp biến. Mọi causal role kinh tế vẫn cần substantive review trước một adjustment set chính thức.

![Final DAG](dag/final_dag.png)

## 17. Hạn chế và điểm cần xác nhận

- Chốt định nghĩa intervention cho tỷ trọng Nhà nước và xác nhận outcome CT0064. State sector không đồng nhất chi đầu tư phát triển ngân sách.
- Mandatory economic confounders chưa được xác nhận; toàn bộ causal interpretations là conditional/exploratory. Không có experimental assignment hay instrument.
- Lag một năm tránh contemporaneous controls nhưng không giải quyết anticipated growth, prior-treatment confounding, spillovers hoặc unobserved provincial heterogeneity.
- Region controls không thay province FE. Clustered DML CI không xử lý phụ thuộc liên tỉnh/common shocks; CF CI/calibration còn giới hạn.
- Chỉ 504 quan sát và 63 cụm; nhiều biến tương quan, missing định kỳ, series breaks, dữ liệu sơ bộ/hồi tố. Không có ground-truth causal effect.
- Có thể cần temporal sensitivity, loại năm sơ bộ, robust outcome definitions hoặc richer history ở giai đoạn sau; các kiểm tra chưa thực hiện được không được trình bày như kết quả đã chạy.
- Thiếu nguồn kinh tế riêng cho các mechanisms ở Việt Nam; các hypotheses `PLAUSIBLE` và `UNEXPLAINED` cần reviewer/domain expert đánh giá.
- Baseline adaptation không phải reproduction số liệu/kết quả gốc của bốn paper, không có methodological novelty.

![Data diagnostics](figures/data_diagnostics.png)

## 18. Tài liệu tham khảo

{REFS}
'''
    (out/'feature_engineering_report.md').write_text(report,encoding='utf-8')
    markdown_pdf(report,out/'feature_engineering_report.pdf')
