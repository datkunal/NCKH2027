# Phase 2: causal review, validation và report v2

Tiếp tục baseline Phase 1, không xây lại pipeline. Source model được sao chép
từ `../src/modeling.py` và chỉ mở rộng historical temporal evaluation/provenance;
RF 120 cây, min leaf 10, depth 6 và EconML GRF 400 cây, leaf 12, depth 5 cùng các
settings khác được giữ nguyên. Alpha grid và seeds không đổi.

## Chạy lại

Từ gốc repo `NCKH2027`, dùng virtualenv/dependencies Phase 1:

```bash
feature_engineering/.venv/bin/python feature_engineering/prepare_inputs.py
feature_engineering/.venv/bin/python feature_engineering/phase2/run.py
feature_engineering/.venv/bin/python -m unittest discover -s feature_engineering/phase2 -p 'test_phase2.py' -v
```

Output mặc định: `feature_engineering/outputs/regularization_feature_engineering_phase2/`.
Mỗi scenario có checkpoint; chạy lại chỉ tái dùng experiments đã hoàn thành nếu
evaluation lock (features/sample/config/model source) không đổi. Không rerun các
models chỉ vì sửa report hoặc summaries. Nếu thay đổi specification, chọn output
mới, ví dụ `--output feature_engineering/outputs/phase2_new_spec`.

Report generator cần `xelatex`, các gói fontspec/amsmath/amssymb/booktabs/longtable/
tabularx/graphicx/float/enumitem/hyperref và Latin Modern fonts. Không tìm được source
LaTeX của v1 trong workspace; v2 dựng lại format từ PDF: article 11pt, A4, margin
22mm, Latin Modern, đúng 18 mục và các đoạn Giải thích/Lưu ý/Công việc tiếp theo.

PDF và editable TeX v2 ở thư mục output Phase 2; báo cáo tổng hợp chính thức để đọc ở
`reports/feature_engineering_report_final.pdf/.tex` từ gốc repo. V1 tham chiếu ở
`reports/archive/feature_engineering_report_v1.pdf`.
Bản TeX self-contained cùng figures/dag nằm trong thư mục output. Compile lại:

```bash
cd feature_engineering/outputs/regularization_feature_engineering_phase2
xelatex -interaction=nonstopmode -halt-on-error feature_engineering_report_v2.tex
xelatex -interaction=nonstopmode -halt-on-error feature_engineering_report_v2.tex
```

## Design và kết quả bàn giao

- Primary vẫn 504 tỉnh–năm, X(t−1), D(t), Y(t+1). Có 10 quarantined candidates,
  thêm một land-use ratio đã kiểm tra CT0009/CT0008. Universe sau fold eligibility:
  Full 94, Lasso final 33, Elastic Net final 34.
- Bảo vệ 10 economic variables theo **giả định chưa được mentor duyệt**, cùng 12
  design controls; năm moderators nằm trong protected core. Không tuyên bố đã
  xác nhận mandatory economic confounders. Tất cả vẫn được penalize trong Lasso/EN
  predictive regressions; forced retention chỉ xảy ra khi tạo downstream sets.
- Primary compact recommendation: Lasso theo provisional 2% mean-loss rule.
  Giữ Full và EN; temporal CF sensitivity vượt ngưỡng nên chưa có một bộ robust
  duy nhất. Không lựa chọn theo causal effect/significance.
- Pure outcome/treatment/union frequency/Jaccard tách forced insertion. Có thêm
  pure-unforced statistics, coefficients, inner solver diagnostics, outer
  preprocessing configurations, fold assignments và OOF residuals.
- Paired province bootstrap: 2.000 draws trên fixed OOF predictions, average
  seeds trước khi resample. CI không bao phủ refitting và không là formal NI.
- Sensitivities: bỏ 120 preliminary outcomes, tám discrepancies, 22 flagged
  treatment/outcome breaks, missing 40/80%, temporal holdout 126 observations
  với train 315 và embargo t=2021. Đây là internal historical validation.
- Calibration kiểm tra WLS-equivalence và within-fold/fold-by-residual regression;
  coefficients vẫn âm, không dùng forest hiện tại để rank policy.
- Không có UNEXPLAINED trong bộ Lasso refit đề xuất; vẫn có các candidate chưa
  giải thích/quarantine. Không đánh đồng việc loại biến với đã giải thích được nó.

## Các artifacts chính

- `engineered_dataset.csv`, `engineered_dataset_before_imputation.csv`;
  các prefix `full`, `lasso`, `elastic_net` có file `_before_imputation.csv`
  và `_exploratory_refit.csv` riêng.
  Bản refit dùng median full sample; đánh giá lại phải dùng before-imputation.
- `data_dictionary.csv`, `economic_causal_review_all_candidates.csv`,
  `review_14_unexplained.csv`, `transformation_ledger.csv`, catalog/audit CSVs.
- `adjustment_specification.json`, `selected_features.json`,
  `preprocessing_configuration.json`, `frozen_handoff.json`, `evaluation_lock.json`.
- `experiment_comparison.csv`, `sensitivity_results.csv`,
  `metrics_by_seed_fold.csv`, `paired_r_loss.csv`, `pure_selection_stability.csv`,
  `selection_frequency.csv`, `phase1_phase2_common_reference_comparison.csv`.
- Mỗi scenario folder có seed-level DML/CF, OOF, folds, solver, coefficients,
  selection và preprocessing state riêng. Các R-loss chỉ so sánh trong cùng
  scenario/reference hoặc bảng common-reference riêng.
- `cf_calibration_investigation.csv`, `overlap_by_province.csv`, `overlap_by_year.csv`.
- `dag/`: high-level/detailed PNG/PDF/DOT, nodes/edges, variable mappings và giải thích.
- `economic_interpretation.md`, `unexplained_features.json`, verified sources.
- `run_manifest.json`, `logs/`, test output: hashes xác nhận Phase 1, v1 và dữ liệu
  gốc được giữ nguyên. Dependencies dùng `../requirements.lock.txt`.

Các nội dung cần mentor xác nhận: intervention, official outcome choice, causal
roles/edges, protected economic core, tolerance và lựa chọn chính thức. Các việc
chưa chạy: richer lags, alternative panel-aware specification và fully valid CF
panel inference. Không báo chúng như kết quả đã hoàn thành.

## Gói bàn giao hiện tại

Chạy `feature_engineering/final/package_delivery.py` từ gốc repo. ZIP cùng
inventory/SHA-256 được lưu tại `../deliverables/` ngoài repo; file receipt là
`NCKH2027_package_receipt.json`. Source và outputs cần tái lập được commit trên
branch `regularization`; các bản trùng dùng liên kết tương đối nội bộ.
Tài liệu giao việc/receipts cũ và packager chuyển tiếp không cần nữa đã archive;
xem `reports/publish_cleanup.json` để truy vết.
