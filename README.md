# NCKH2027 — Regularization-based Feature Engineering

Nghiên cứu tỷ trọng vốn đầu tư khu vực Nhà nước năm t và tăng trưởng GRDP thực
năm t+1 trên dữ liệu 63 tỉnh, 2015–2024. Unit of analysis là tỉnh–năm; không có
sector model. Báo cáo final tổng hợp toàn bộ công việc và kết quả của v1/v2.

## Đọc và sử dụng kết quả

- **[Báo cáo final PDF](reports/feature_engineering_report_final.pdf)** và
  [editable LaTeX](reports/feature_engineering_report_final.tex).
- [Source, commands và hướng dẫn chọn dataset](feature_engineering/README.md).
- [Kết quả hiện tại — Phase 2](feature_engineering/outputs/regularization_feature_engineering_phase2/).
- [Trạng thái công việc, kiểm tra và cleanup](reports/README.md).

Đề xuất gọn provisional: **Lasso 33 inputs** (21 economic + 12 design controls).
Full 94 và Elastic Net 34 được giữ để đối chiếu. Full có primary R-loss thấp nhất;
CF temporal sensitivity không ủng hộ một bộ giảm chiều thắng ổn định. Các giả định
causal và protected economic core vẫn cần mentor xác nhận.

## Cấu trúc chính

```text
NCKH2027/
├── AGENTS.md
├── original_data_process/       snapshot gốc: dữ liệu, scripts, notebooks; không sửa
├── feature_engineering/
│   ├── data/input/              các bản sao đầu vào có provenance/hashes
│   ├── src/, tests/             implementation và checks Phase 1
│   ├── phase2/                  review, validation và sensitivity Phase 2
│   ├── final/                   dựng report final, validation, packaging, cleanup
│   ├── references/              supplied papers và reading notes
│   ├── outputs/
│   │   ├── regularization_feature_engineering/         Phase 1 được bảo toàn
│   │   └── regularization_feature_engineering_phase2/  datasets/kết quả hiện tại
│   └── requirements*.txt        dependency constraints/lock
└── reports/
    ├── feature_engineering_report_final.pdf/.tex
    ├── archive/                báo cáo v1 tham chiếu giữ nguyên
    ├── logs/                   compile và validation logs final
    └── *.json                  provenance, validation và cleanup ledgers
```

Dữ liệu gốc luôn giữ nguyên trong `original_data_process/`. Mọi xử lý thực hiện
trên bản sao trong `feature_engineering/`, theo [AGENTS.md](AGENTS.md).
Bản v2 PDF/TeX được giữ tại thư mục outputs Phase 2 cùng assets tương ứng.
Các file tạm, cache và ZIP/PDF trùng đã dọn; bản bàn giao ZIP tổng hợp ở thư mục
`../deliverables/` ngoài repo; đường dẫn/hashes ở
`../deliverables/NCKH2027_package_receipt.json` sau khi đóng gói.
Môi trường cài sẵn nằm ngoài repo, `.venv` là liên kết tương thích được Git ignore.

## Tái tạo báo cáo mà không chạy lại experiments

```bash
PYTHONDONTWRITEBYTECODE=1 feature_engineering/.venv/bin/python feature_engineering/final/build_report.py
PYTHONDONTWRITEBYTECODE=1 feature_engineering/.venv/bin/python feature_engineering/final/validate_delivery.py
```

Cần XeLaTeX và Latin Modern để dựng final PDF. Xem hướng dẫn cài dependencies,
chạy models và điều kiện sử dụng dataset trong `feature_engineering/README.md`.
Nhánh làm việc và bàn giao: `regularization`. Dữ liệu gốc, source, báo cáo final
và research artifacts được version-control trên nhánh này.

Các CSV/ảnh có nội dung trùng sử dụng liên kết tương đối nội bộ repo; mọi tên
file cần cho pipeline vẫn truy cập được. Tài liệu giao việc và receipts cũ không
cần cho tái lập đã chuyển ra archive ngoài repo; xem `reports/publish_cleanup.json`.
