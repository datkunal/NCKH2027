# Regularization-based Feature Engineering và đánh giá nhân quả thăm dò

Ngày thực hiện: 25/12/2026. Nhánh regularization. Dữ liệu thực; không sinh dữ liệu giả. Trạng thái: đã thực thi sáu experiments, diễn giải nhân quả còn phụ thuộc các giả định chưa xác minh.

## 1. Bài toán và mục tiêu

Đánh giá sự liên quan đã điều chỉnh của tỷ trọng vốn đầu tư thực hiện khu vực Nhà nước tại tỉnh i năm t với tăng trưởng GRDP thực tổng thể năm t+1. Đơn vị duy nhất là tỉnh–năm. Không chia dữ liệu hay ước lượng theo ngành. Regularization là bước chuẩn bị đặc trưng; DML và Causal Forest là downstream baselines cố định.

## 2. Đặc điểm và chất lượng dữ liệu

Bản sao panel có 630 dòng, 97 cột, 63 tỉnh, 2015–2024; balanced panel, 0 dòng trùng khóa. Có 87 biến kinh tế trong panel. Long-format có 1.458 chỉ tiêu danh mục nhưng pipeline không tự động kéo toàn bộ vào candidate set khi chưa review định nghĩa. Bộ candidate gồm 105 cột sau transformations, sáu tỷ số và 12 design controls.

Audit lưu missingness, unique/near-constant fraction, 30 cặp tương quan tuyệt đối ít nhất 0,95, cờ series breaks và sơ bộ. Correlation chỉ là audit, không dùng để suy luận causal edges hoặc xóa hàng loạt biến. Thu nhập/nghèo thiếu khoảng nửa số năm; imputation không phục hồi thông tin bị thiếu. Có 120 outcome sơ bộ trong mẫu; dữ liệu là vintage hồi tố, không phải dữ liệu có sẵn theo thời gian thực.

## 3. Treatment và outcome

Treatment: D(i,t) = 100 × invest_state(i,t) / invest_total(i,t). Tử số CT0376, mẫu số CT0375 đều là vốn đầu tư thực hiện, giá hiện hành, tỷ đồng. D ở đơn vị điểm phần trăm tỷ trọng, không phải mức đầu tư công ngân sách. Khu vực Nhà nước rộng hơn riêng chi ngân sách; tăng tỷ trọng có thể do tử số tăng hoặc mẫu số/đầu tư tư nhân giảm. Chưa có intervention mapping chính thức phân biệt các cơ chế này: cần người nghiên cứu xác nhận.

Outcome chính: Y(i,t+1) = grdp_growth_index(i,t+1) − 100, chỉ số CT0064 theo giá so sánh 2010. Chọn tăng trưởng tổng thể, không dùng GRDP/người làm outcome. Nguồn dự án cũ có nội dung multi-outcome không còn thuộc phạm vi nhiệm vụ này. Lựa chọn chỉ tiêu chính thức là quyết định adaptation được công bố, cần xác nhận cuối cùng về estimand.

Công thức audit: Y_levels(i,t+1) = 100 × [GRDP_real(i,t+1)/GRDP_real(i,t) − 1]. Có 8 quan sát lệch trên 5 điểm phần trăm; chênh lệch tuyệt đối lớn nhất 62.21. Không thay outcome chính bằng tỷ số mức qua các series breaks. Công thức audit không phải robustness causal experiment riêng.

## 4. Temporal alignment

Ghép exact keys (province_id,t−1), (province_id,t), (province_id,t+1), không dùng positional shift mặc định. Loại 63 quan sát t=2015 thiếu covariates 2014 và 63 quan sát t=2024 chưa có outcome 2025. Mẫu chung: 504 quan sát, t=2016–2023, outcome 2017–2024. Tất cả covariates kinh tế là t−1; không có biến t+1, tử số/mẫu số treatment cùng năm t, hay GRDP t làm controls. Các số liệu t−1 có thể đã được sửa hồi tố, nên temporal validity theo economic reference year chưa bảo đảm availability theo publication vintage.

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

Lasso đặt ρ=1; Elastic Net xét ρ ∈ {0,2; 0,5; 0,8}. Grid α gồm chín giá trị 1 đến 0,002. Inner grouped 3-fold CV chọn MSE nhỏ nhất, riêng cho l(X)=E[Y|X] và m(X)=E[D|X]. Threshold hệ số chuẩn hóa khác 0 là 10⁻⁶. Hợp outcome-selected và treatment-selected với design controls là quyết định engineering, không đề xuất phương pháp mới. Thêm năm moderators prespecified cho cả Lasso và Elastic Net để không phụ thuộc hoàn toàn vào prediction selection.

Lưu coefficient chuẩn hóa và hệ số theo đơn vị input, α, ρ, selection frequencies theo sáu outer fits, OOF RMSE/MAE, Jaccard stability. 0/24 nuisance fits chạm biên grid α; đây là hạn chế tuning hữu hạn được lưu, không mở rộng grid sau khi xem evaluation winner.

Solver tối đa 50000 iterations, tolerance 1e-05. Một tổ hợp α/ρ không hội tụ trong bất kỳ inner fold nào bị đánh dấu không hợp lệ cho CV, không được chọn dựa trên loss chưa đáng tin cậy. Lưu toàn bộ dual gaps/iterations và convergence flags trong regularization_cv_solver_diagnostics.csv; ghi nhận 0 cảnh báo ở các alpha paths của outer-training selection. Các final fits được chọn phải hội tụ; cảnh báo ở candidate paths không bị che thành kết quả hội tụ thành công.

## 9. Baseline DML

Learner cố định RandomForestRegressor: 120 cây, min leaf=10, max depth=6; cùng quy tắc cho cả hai nuisance tasks và cả ba bộ biến. Với OOF predictions:

u_j = Y_j − l_hat[-fold](X_j); v_j = D_j − m_hat[-fold](X_j).

θ_hat = Σ(v_j u_j) / Σ(v_j²); ψ_j(θ) = v_j(u_j − θ v_j).

Province-cluster sandwich: SE² = [G/(G−1)] × Σ_g [Σ_(j in g) ψ_j]² / [Σ_j v_j²]², G=63. CI dùng t_(62). Không có province FE, chỉ region/calendar controls. Common shocks/spatial dependence ngoài cụm chưa giải quyết; vì vậy suy luận vẫn thăm dò. PLR slope có thể là residual-variance-weighted average dưới heterogeneous effects, không tự đồng nhất với mean forest slope hay average derivative tổng quát.

## 10. Baseline Causal Forest

Dùng implementation sẵn EconML 0.16.0 grf.CausalForest; môi trường không có R. Forest 400 cây, honest=True, min leaf=12, depth=5, max_features=sqrt, max_samples=0,45, min_var_fraction_leaf=0,01, inference=False, fit_intercept=False. Ước lượng local moment E[v(u−τ(X)v)|X]=0. Inner OOF residuals trong outer training được tạo bằng selection học lại trên từng inner-training subset. Outer held-out observations không tham gia chọn features, median, standardization, nuisance fit hay forest fit của chính chúng.

Adjustment variables và moderators cùng nằm trong X của implementation, không có tách riêng trong GRF baseline này. Mean τ_hat là sample mean conditional partial slopes, có diễn giải causal marginal effect chỉ dưới điều kiện phù hợp và locally linear response đối với D. Forest SE/CI để NA: honesty/subsampling ở mức dòng chưa hỗ trợ province-cluster inference. Phân tán τ_hat chỉ mô tả heterogeneity dự báo, không tự chứng minh heterogeneity nhân quả.

## 11. Experimental protocol

Hai seed [20261225, 20261226]; mỗi seed 3 outer folds theo tỉnh. Mỗi tỉnh chỉ ở một test fold, không chia ngẫu nhiên theo dòng. Inner grouped 3-fold chọn α/ρ, và cross-fit nuisance training residuals của forest. Mục tiêu đánh giá: tỉnh chưa có trong training trong cùng giai đoạn lịch sử; không phải dự báo tương lai. Không có cam kết temporal out-of-time validation. Dữ liệu các năm sau của tỉnh training có thể xuất hiện trong mô hình đánh giá tỉnh holdout ở năm trước; đây là retrospective cross-province design đã công bố, không phải real-time forecasting.

So sánh E1–E6 giữ cùng quan sát, seed, folds, preprocessing rules và downstream learner settings. R-loss = mean[(u_ref − τ_hat_test v_ref)²], dùng chung reference residuals từ full-features OOF nuisance. DML R-loss dùng θ_train ước lượng hoàn toàn trong outer training, không dùng pooled θ tính trên test labels. Forest calibration là clustered linear diagnostic với regressor v_ref(τ_hat−mean τ_hat), không là kiểm định đầy đủ các assumptions.

## 12. Kết quả thực nghiệm

Metrics dưới đây là trung bình hai seed; cột Mean p là số biến trung bình ở outer training. Final refit p trong file feature_engineering_metrics.csv có thể khác vì handoff dùng toàn bộ mẫu.

| Exp   | Model         | Features    |   Mean p |   RMSE Y |   RMSE D |   R-loss |
|:------|:--------------|:------------|---------:|---------:|---------:|---------:|
| E1    | DML           | full        | 103.0000 |   3.3977 |   5.9930 |  11.7418 |
| E2    | DML           | lasso       |  38.5000 |   3.3753 |   5.9169 |  11.7569 |
| E3    | DML           | elastic_net |  38.0000 |   3.4105 |   5.8845 |  11.7436 |
| E4    | Causal Forest | full        | 103.0000 |   3.3977 |   5.9930 |  11.8352 |
| E5    | Causal Forest | lasso       |  38.5000 |   3.3753 |   5.9169 |  11.8884 |
| E6    | Causal Forest | elastic_net |  38.0000 |   3.4105 |   5.8845 |  11.8878 |

![R-loss comparison](figures/r_loss_comparison.png)

Tác động theo seed thứ nhất và kiểm tra độ nhạy seed thứ hai, đơn vị điểm phần trăm tăng trưởng trên 1 điểm phần trăm tỷ trọng đầu tư:

| Exp   | Slope seed 1   | SE     | CI low   | CI high   | Slope seed 2   |
|:------|:---------------|:-------|:---------|:----------|:---------------|
| E1    | -0.0263        | 0.0283 | -0.0829  | 0.0303    | -0.0113        |
| E2    | -0.0273        | 0.0293 | -0.0858  | 0.0312    | -0.0148        |
| E3    | -0.0317        | 0.0301 | -0.0917  | 0.0284    | -0.0193        |
| E4    | -0.0329        | NA     | NA       | NA        | -0.0510        |
| E5    | -0.0448        | NA     | NA       | NA        | -0.0516        |
| E6    | -0.0391        | NA     | NA       | NA        | -0.0508        |

NA trong CI forest là không có suy luận hợp lệ theo panel, không phải bằng 0. Hai seed chỉ là đánh giá nhạy cảm với partition, không phải hai mẫu độc lập.

## 13. So sánh bộ đặc trưng

| Features    |   p final |   Reduction |   Jaccard |
|:------------|----------:|------------:|----------:|
| full        |       103 |      0.0000 |    1.0000 |
| lasso       |        35 |      0.6602 |    0.5967 |
| elastic_net |        43 |      0.5825 |    0.5777 |

Trong lần chạy này, Full features có R-loss trung bình thấp nhất ở cả hai downstream models: DML 11.7418 và Causal Forest 11.8352. Elastic Net lần lượt là 11.7436 và 11.8878, nên không có bằng chứng downstream rằng bộ giảm chiều vượt Full. Elastic Net giảm RMSE treatment từ 5.9930 xuống 5.8845, nhưng RMSE outcome tăng từ 3.3977 lên 3.4105. Lasso có RMSE outcome thấp hơn Full trong trung bình hai seed, dù R-loss không tốt hơn.

Tất cả khoảng tin cậy DML trong hai seed đều bao gồm 0. Không suy ra tác động âm đã được xác nhận chỉ từ dấu point estimate. Calibration slope của forest trong sáu kết quả đều âm (khoảng -2.69 đến -1.30); diagnostic này không hỗ trợ xếp hạng heterogeneity dự báo, nên không khuyến nghị dùng forest hiện tại để xếp hạng chính sách địa phương.

RMSE/R-loss thấp không chứng minh bộ biến tối ưu nhân quả; không lựa chọn theo dấu, độ lớn effect hay p-value. Alpha grid, giới hạn dữ liệu và thiết kế nuisance có thể chi phối kết quả. Jaccard có thể tăng do design controls/moderators luôn được giữ; stability outcome/treatment selection thuần được báo riêng. Selection-frequency plot dùng union coefficients khác 0, không mặc định forced controls được Lasso/Elastic Net lựa chọn.

## 14. Bộ biến đề xuất

Quy tắc prespecified: Elastic Net union của outcome/treatment selection + 12 design controls + năm moderators. Đề xuất là provisional để review, không khẳng định hơn Full/Lasso về causal quality. Final refit có 43 inputs. Handoff full-sample refit không phải bộ biến cố định đã được đánh giá độc lập; đánh giá ở trên áp dụng cho selection procedure theo folds.

lag__sex_ratio, lag__birth_rate, lag__death_rate, lag__tfr, lag__out_migration_rate, lag__literacy_rate, lag__trained_labor_rate, lag__unemployment_rate, lag__grdp_growth_index, lag__log1p_budget_exp_dev_invest, lag__log1p_invest_fdi, lag__log1p_fdi_projects, lag__log1p_firms_new, lag__signedlog_firm_profit, lag__industrial_production_index, lag__log1p_freight, lag__log1p_housing_floor_area, lag__log1p_fixed_phone_subs, lag__vaccination_rate, lag__log1p_grdp_pc, lag__log1p_grdp_real_pc, lag__grdp_deflator, lag__urbanization_rate, lag__invest_to_grdp, lag__budget_rev_domestic_to_grdp, lag__budget_exp_dev_invest_to_grdp, lag__students_per_teacher, lag__share_grdp_ind, lag__share_grdp_serv, lag__share_employed_ind, lag__state_investment_share, region_MRD, region_NCC, region_NMM, region_RRD, region_SE, treatment_year_2017, treatment_year_2018, treatment_year_2019, treatment_year_2020, treatment_year_2021, treatment_year_2022, treatment_year_2023

engineered_dataset.csv có 504 dòng, identifier/treatment/outcome và inputs đã impute theo median final sample; có thể đưa vào forest ngay để refit thăm dò. engineered_dataset_before_imputation.csv phải được dùng nếu đánh giá lại để fit preprocessing trong training. Bản standardized và bản lag economic-scale cùng preprocessing_config.json được bàn giao để truy vết.

## 15. Diễn giải kinh tế

economic_interpretation.md trình bày từng biến giữ lại, definition, transformation, timing, statistical evidence và hypothesis kinh tế khi có. Có 14 biến đề xuất `UNEXPLAINED`: lag__sex_ratio, lag__birth_rate, lag__death_rate, lag__tfr, lag__out_migration_rate, lag__literacy_rate, lag__log1p_fdi_projects, lag__signedlog_firm_profit, lag__industrial_production_index, lag__log1p_freight, lag__log1p_housing_floor_area, lag__log1p_fixed_phone_subs, lag__vaccination_rate, lag__grdp_deflator. Không điền cơ chế giả để hoàn chỉnh bảng. `PLAUSIBLE` là hypothesis, không phải bằng chứng thực nghiệm Việt Nam. Không diễn giải hệ số nuisance như causal effect và không suy ra biến bị Lasso bỏ là vô nghĩa kinh tế.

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

- Ahrens, A., Chernozhukov, V., Hansen, C., Kozbur, D., Schaffer, M., & Wiemann, T. *An Introduction to Double/Debiased Machine Learning*. Bản PDF local arXiv:2504.08324v2, 12/02/2026, ngày bản thảo 16/02/2026. https://arxiv.org/abs/2504.08324v2
- Tang, W., & Zhou, Q. (2025). *Can green financial policy drive urban carbon unlocking efficiency? A causal inference approach based on double machine learning*. Frontiers in Environmental Science 13, 1608475. https://doi.org/10.3389/fenvs.2025.1608475
- Stetter, C., Mennig, P., & Sauer, J. (2022). *Using Machine Learning to Identify Heterogeneous Impacts of Agri-Environment Schemes in the EU: A Case Study*. European Review of Agricultural Economics 49(4), 723–759. https://doi.org/10.1093/erae/jbab057 . Đã đọc bản tác giả trong luận án TUM, Chương 5, §5.3–5.4, PDF tr.151–156; không giả nhận đã truy cập bản typeset sau paywall.
- Rehill, P. *How do applied researchers use the Causal Forest? A methodological review*. arXiv:2404.13356v2. https://arxiv.org/html/2404.13356v2 ; §4.2, §5.1–5.3.
- EconML 0.16.0, `econml.grf.CausalForest`, API và phương trình local moments: https://www.pywhy.org/EconML/_autosummary/econml.grf.CausalForest.html
- GSO, ba ấn phẩm dữ liệu tỉnh 2015–2024; danh mục `indicators.csv`, code tạo dữ liệu gốc và nhật ký `corrections.csv`. Đơn vị hành chính lịch sử 63 tỉnh, không ánh xạ sang địa giới mới.

