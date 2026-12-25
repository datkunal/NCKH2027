# Feature engineering — hướng dẫn tổng hợp

Kết quả hiện tại là Phase 2, tổng hợp cùng Phase 1 trong
[báo cáo final](../reports/feature_engineering_report_final.pdf).
Phase 1 được giữ nguyên để truy vết; EN 43 của Phase 1 là đề xuất lịch sử,
không phải bộ biến khuyến nghị hiện tại.

## Chọn đúng dữ liệu

Mọi đường dẫn sau tính từ `feature_engineering/`:

- Hiện tại: `outputs/regularization_feature_engineering_phase2/`.
- `engineered_dataset_before_imputation.csv`: Lasso 33 inputs và metadata,
  dùng cho đánh giá mới với preprocessing học trên training folds.
- `engineered_dataset.csv`: cùng Lasso inputs, median-imputed toàn mẫu,
  chỉ dành cho exploratory refitting, không dùng để tuyên bố held-out performance.
- `full_before_imputation.csv`, `lasso_before_imputation.csv`,
  `elastic_net_before_imputation.csv`: Full 94/Lasso 33/EN 34 alternatives.
- Các file `_exploratory_refit.csv`: bản imputed tương ứng.
- `selected_features.json`, `frozen_handoff.json`, `preprocessing_configuration.json`:
  features, protected core, transforms, imputation và trạng thái provisional.

Primary sample: 504 tỉnh–năm, treatment 2016–2023, outcome 2017–2024,
economic covariates t−1. D = 100 × invest_state/invest_total; Y = official real
GRDP growth index CT0064(t+1) − 100. Không chia models theo ngành.
Lasso 33 chỉ là compact recommendation; giữ Full/EN vì temporal CF losses
vượt tolerance 2%. Protected economic core và causal roles cần mentor duyệt.

## Môi trường và chạy models

Chạy từ gốc repo, Python 3.12. Môi trường hiện tại vẫn dùng được qua `.venv`;
khi clone mới, tạo môi trường và cài lock:

```bash
python3 -m venv feature_engineering/.venv
feature_engineering/.venv/bin/pip install -r feature_engineering/requirements.lock.txt
feature_engineering/.venv/bin/python feature_engineering/prepare_inputs.py
```

Phase 1 baseline (chỉ chạy nếu cần tái tạo kết quả lịch sử):

```bash
feature_engineering/.venv/bin/python feature_engineering/run_pipeline.py --output /tmp/nckh2027_phase1_rerun
PYTHONDONTWRITEBYTECODE=1 feature_engineering/.venv/bin/python -m unittest discover -s feature_engineering/tests -v
```

Không ghi đè snapshot outputs Phase 1 đã lưu. Để chạy Phase 2 trên checkpoint
hiện có hoặc output mới, xem [phase2/README.md](phase2/README.md). Nếu thay
specification, dùng `--output` mới để tránh trộn kết quả. Model settings được giữ
cố định; các lần chạy báo cáo/cleanup không refit mô hình.

Baseline dùng scikit-learn/EconML 0.16.0 cho continuous treatment, không chuyển
framework. DML SE cụm tỉnh chưa xử lý common/spatial shocks; CF CI là NA vì
chưa có inference phù hợp panel. Không dùng calibration âm để rank policy.

## Báo cáo final, checks và đóng gói

```bash
PYTHONDONTWRITEBYTECODE=1 feature_engineering/.venv/bin/python feature_engineering/final/build_report.py
PYTHONDONTWRITEBYTECODE=1 feature_engineering/.venv/bin/python feature_engineering/final/validate_delivery.py
PYTHONDONTWRITEBYTECODE=1 feature_engineering/.venv/bin/python feature_engineering/final/package_delivery.py
```

Final renderer cần `xelatex`, Latin Modern và các gói TeX được liệt kê trong
README Phase 2. Bản Phase 1 dùng ReportLab/DejaVu fonts; không cần R/API key.

## Artifact map

- Phase 1: `outputs/regularization_feature_engineering/` — sáu baseline
  experiments, reports, dictionaries, OOF, DAG và 14 unexplained handoff inputs.
- Phase 2: `outputs/regularization_feature_engineering_phase2/` — sáu primary
  experiments và sáu sensitivities, fold/seed metrics, paired loss, pure selection,
  overlap/calibration, review mọi candidate, detailed DAG, dictionaries/ledger.
- `src/`: prepare, modeling, DAG, delivery/report Phase 1.
- `phase2/`: design review, modeling adaptation, analysis, report v2 và tests.
- `final/`: tổng hợp report, final validation, archive và cleanup có ledger.
- `references/papers/`: hai supplied methodological PDFs;
  `references/source_reading_notes.md`: nguồn thực sự đọc và apply/adapt decisions.
- `../reports/`: bản final PDF/TeX, v1 archive, validation/provenance/cleanup logs.

Copied inputs và môi trường được ignore trong Git; `prepare_inputs.py` tạo lại
inputs từ snapshot gốc. Source, báo cáo và research artifacts được version-control;
CSV/ảnh trùng nội dung dùng liên kết tương đối để giữ các tên tương thích.
Tài liệu giao việc cũ và script cleanup một lần đã chuyển ra archive ngoài repo.
Final delivery ZIP bao gồm source, copied inputs, cả hai bộ outputs và
reports và toàn bộ snapshot `original_data_process/`, kể cả các PDF dữ liệu gốc.
ZIP không bao gồm installed environment hoặc Git history.
