# Quy tắc làm việc trong repo

- Giữ nguyên nội dung `original_data_process/`: đây là bản gốc gồm dữ liệu,
  script, notebook và cấu hình để đối chiếu.
- Trước khi xử lý một file trong thư mục gốc, tạo bản sao ở thư mục làm việc
  riêng, ví dụ `feature_engineering/`. Chỉ sửa và chạy trên bản sao.
- Khi sao chép script/notebook, cập nhật đường dẫn để mọi thao tác ghi đều
  hướng đến thư mục làm việc riêng. Không ghi đầu ra vào `original_data_process/`.
- Chỉ sao chép các file cần cho bước xử lý; ghi rõ nguồn của bản sao và phép
  biến đổi trong code hoặc tài liệu đi kèm.
- Nếu cần thay đổi chính bản gốc, phải có yêu cầu rõ ràng từ người dùng.
