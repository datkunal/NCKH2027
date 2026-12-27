# Phân tích thăm dò với fixed effects tỉnh

Bổ sung cho báo cáo chính, không thay thế. Code chưa được người thứ hai soát.

## Cách chạy (trong thư mục này, cần mạng để đọc dữ liệu từ GitHub)

    pip install -r requirements.txt
    python fe_lasso.py            # -> lasso_fixed_effects.csv
    python fe_dml.py              # -> dml_fixed_effects.csv (vài phút)
    python fe_causal_forest.py    # -> cf_fixed_effects.csv (vài phút)

Chạy lại sẽ ghi đè các CSV trong thư mục này.
Dùng môi trường riêng: phiên bản thư viện khác requirements của pipeline chính.
