# Báo cáo và kiểm chứng bàn giao cuối

- `feature_engineering_report_final.pdf`: bản đọc chính, gộp đầy đủ v1/v2.
- `feature_engineering_report_final.tex`: editable source, giữ 18 mục và công thức.
- `archive/feature_engineering_report_v1.pdf`: supplied reference, giữ nguyên hash.
- V2 PDF/TeX: `../feature_engineering/outputs/regularization_feature_engineering_phase2/`.
- `final_report_manifest.json`: nguồn artifacts và hashes của report final.
- `final_validation.json`, `logs/`: kiểm tra cuối, tests và compilation logs.
- `repository_cleanup.json`: file đã chuyển/xóa, lý do, hashes và bằng chứng bảo
  toàn dữ liệu gốc/Phase 1. `final_source_manifest.json`: source/config sau cleanup.
- `publish_cleanup.json`: lần dọn trước push, archive tài liệu phụ và hợp nhất
  các bản trùng bằng liên kết tương đối.
- ZIP/receipt/inventory nằm tại `../../deliverables/` ngoài repo; tạo lại bằng
  `feature_engineering/final/package_delivery.py` từ gốc repo.

Receipts thí nghiệm Phase 1/2 mô tả thời điểm chạy; các inventory/receipt ZIP cũ
được chuyển ra archive, không sửa ngược chúng để che thay đổi bố trí file. Dữ liệu, kết quả mô hình và reports cũ
được giữ để đối chiếu. Các PDF/TXT/ZIP trùng và cache bị bỏ có ghi trong ledger.

Bản final không có model fits mới. Recommendation Lasso 33 vẫn provisional;
Full 94, EN 34 được bàn giao. Causal assumptions, intervention, tolerance và
adoption cần mentor xác nhận; richer lags và fully panel-valid CF inference chưa
thực hiện. Chi tiết work-package status ở Mục 17 báo cáo.
